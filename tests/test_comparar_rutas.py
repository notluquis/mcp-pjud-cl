"""El script que compara las rutas de hoy contra las declaradas, sin red."""

import importlib.util
import sys

import httpx2 as httpx
import pytest

from mcp_pjud import client
from mcp_pjud.parser import EstructuraInesperada

from .conftest import raiz_del_repo

RAIZ = raiz_del_repo()
PAGINA = (RAIZ / "tests" / "fixtures" / "consultaUnificada.html").read_text("utf-8", "replace")


@pytest.fixture
def modulo():
    ubicacion = importlib.util.spec_from_file_location(
        "_comparar_rutas", RAIZ / "scripts" / "comparar_rutas.py"
    )
    assert ubicacion is not None
    assert ubicacion.loader is not None
    m = importlib.util.module_from_spec(ubicacion)
    sys.modules["_comparar_rutas"] = m
    ubicacion.loader.exec_module(m)
    yield m
    del sys.modules["_comparar_rutas"]


def _servir(monkeypatch, pagina: str) -> list[str]:
    """El sitio responde `pagina`. Devuelve las URL pedidas, que se llenan al correr."""
    pedidas: list[str] = []

    def transporte(r: httpx.Request) -> httpx.Response:
        pedidas.append(str(r.url))
        return httpx.Response(200, text=pagina)

    original = client.PjudClient.__init__

    def con_doble(self, *args, **kwargs):
        original(self, *args, **kwargs)
        self._http = httpx.Client(transport=httpx.MockTransport(transporte))

    monkeypatch.setattr(client.PjudClient, "__init__", con_doble)
    monkeypatch.setattr(client.time, "sleep", lambda _: None)
    monkeypatch.setenv("MCP_PJUD_CONTACTO", "prueba@contacto.invalid")
    return pedidas


def test_sin_cambios_en_el_sitio_no_hay_diferencias(modulo, monkeypatch, capsys):
    pedidas = _servir(monkeypatch, PAGINA)
    assert modulo.main() == 0
    assert "Sin diferencias" in capsys.readouterr().out
    assert len(pedidas) == 2, f"la comparación cuesta dos peticiones y pidió {pedidas}"


def test_una_ruta_nueva_y_una_retirada_se_nombran(modulo, monkeypatch, capsys):
    """Las dos juntas: con una sola, un conteo que compare totales también pasaría."""
    cambiada = PAGINA.replace("suprema/modal/tomoSuprema.php", "suprema/modal/tomoNuevo.php")
    _servir(monkeypatch, cambiada)
    assert modulo.main() == 1
    salida = capsys.readouterr().out
    assert "nueva     suprema/modal/tomoNuevo.php" in salida
    assert "retirada  suprema/modal/tomoSuprema.php" in salida


def test_otro_prefijo_de_despliegue_no_es_una_diferencia(modulo):
    """`ADIR_<n>` cambia con cada despliegue: si contara, todas las rutas serían nuevas."""
    assert modulo.diferencias(PAGINA.replace("ADIR_871", "ADIR_999")) == ([], [])


def test_una_pagina_de_error_no_se_lee_como_que_el_sitio_quito_todo(modulo, monkeypatch):
    _servir(monkeypatch, "<html><body>Servicio no disponible</body></html>")
    with pytest.raises(EstructuraInesperada, match="prefijo de rutas"):
        modulo.main()


def test_el_parametro_no_se_toma_de_la_ruta_siguiente(modulo):
    """Una llamada sin `data` antes de otra que sí lo trae: el parámetro es de la segunda."""
    javascript = """
        $.ajax({ url: '../ADIR_1/civil/modal/uno.php', type: "POST" });
        $.ajax({ url: '../ADIR_1/civil/modal/dos.php', data: { dtaDos : val } });
    """
    assert modulo.rutas_del_sitio(javascript) == {
        "civil/modal/uno.php": None,
        "civil/modal/dos.php": "dtaDos",
    }
