"""Compara las rutas que la Oficina Judicial Virtual nombra hoy con las que tienen estado.

`docs/estado-de-verificacion.yml` declara el estado de cada ruta, y la suite lo compara contra
una copia guardada de `consultaUnificada.php`. Esa copia envejece: si la plataforma agrega o
quita una ruta, sólo se nota cuando una consulta falla. Esto pide la página de hoy y dice la
diferencia.

Son DOS peticiones, por el mismo transporte que usa el servidor: con su ritmo, su detención
ante un bloqueo y el contacto en el User-Agent. No corre en CI, que nunca consulta al Poder
Judicial. Imprime nombres de ruta y no guarda la página.

    MCP_PJUD_CONTACTO=tu-correo uv run python scripts/comparar_rutas.py

Sale con 1 si hay diferencias. Una ruta nueva se clasifica en el archivo de estado, y para eso
hay que reemplazar además la copia guardada.
"""

from __future__ import annotations

import pathlib
import re
import sys

import yaml

from mcp_pjud.client import BASE, ENTRADA, PORTADA, PjudClient
from mcp_pjud.parser import EstructuraInesperada
from mcp_pjud.server import _contacto

ESTADO = pathlib.Path(__file__).resolve().parents[1] / "docs" / "estado-de-verificacion.yml"


def rutas_del_sitio(javascript: str) -> dict[str, str | None]:
    """Cada ruta que nombra el JavaScript, sin prefijo, con el parámetro con que la pide."""
    rutas: dict[str, str | None] = {}
    for cruda in re.findall(r"[\w./-]+\.php", javascript):
        ruta = re.sub(r"^(?:\.\./)?(?:ADIR_\d+/)?", "", cruda)
        parametro = re.search(
            # Sin cruzar otro `.php`: ahí ya empezó la llamada siguiente.
            re.escape(ruta) + r"'(?:(?!\.php).){0,300}?data\s*:\s*\{\s*(\w+)",
            javascript,
            re.DOTALL,
        )
        rutas[ruta] = parametro.group(1) if parametro else None
    return rutas


def pagina_de_hoy(cliente: PjudClient) -> str:
    cliente._req("GET", ENTRADA, headers={"Referer": PORTADA})
    pagina = cliente._req(
        "GET", f"{BASE}/consultaUnificada.php", headers={"Referer": f"{BASE}/indexN.php"}
    ).text
    # Una página de error con HTTP 200 diría que el sitio quitó todas sus rutas.
    if not re.search(r"ADIR_\d+", pagina):
        raise EstructuraInesperada(
            "consultaUnificada.php respondió sin el prefijo de rutas: no es la página de "
            "consulta, así que no hay con qué comparar."
        )
    return pagina


def diferencias(pagina: str) -> tuple[list[str], list[str]]:
    """Las rutas que el sitio nombra y no tienen estado, y las que lo tienen y ya no nombra."""
    declaradas = {e["nombre"] for e in yaml.safe_load(ESTADO.read_text("utf-8"))["rutas"]}
    hoy = set(rutas_del_sitio(pagina))
    return sorted(hoy - declaradas), sorted(declaradas - hoy)


def main() -> int:
    with PjudClient(_contacto()) as cliente:
        nuevas, retiradas = diferencias(pagina_de_hoy(cliente))
    for ruta in nuevas:
        print(f"nueva     {ruta}")
    for ruta in retiradas:
        print(f"retirada  {ruta}")
    if not nuevas and not retiradas:
        print("Sin diferencias: el sitio nombra las mismas rutas que tienen estado.")
    return bool(nuevas or retiradas)


if __name__ == "__main__":
    sys.exit(main())
