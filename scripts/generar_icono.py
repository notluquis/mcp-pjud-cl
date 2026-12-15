"""Rasteriza el icono del servidor al PNG que piden el paquete MCPB y el plugin.

La fuente es `_ICONO_SVG` de `server.py`, que es lo que el servidor anuncia por el protocolo.
Los dos formatos de distribución no aceptan SVG: el manifiesto MCPB exige PNG y recomienda
512x512, y el directorio de plugins de Claude Code pide un PNG cuadrado de 512 a 2048 px.

El PNG lleva adentro, en un bloque `tEXt`, la suma SHA-256 del SVG del que salió. Así el
guardia de `tests/test_documentacion.py` compara el icono versionado contra la fuente sin
tener que rasterizar: `rsvg-convert` no es dependencia del proyecto y en CI no está.

Uso, cada vez que cambie `_ICONO_SVG`:

    uv run python scripts/generar_icono.py
"""

from __future__ import annotations

import hashlib
import pathlib
import shutil
import struct
import subprocess
import sys
import zlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from mcp_pjud.server import _ICONO_SVG  # noqa: E402

#: Dónde queda el PNG. Lo leen `manifest.json` y el plugin.
DESTINO = RAIZ / "plugin" / "icon.png"
LADO = 512
#: La clave del bloque `tEXt` con la suma del SVG de origen.
CLAVE = b"mcp-pjud:svg-sha256"


def suma_del_svg() -> str:
    return hashlib.sha256(_ICONO_SVG.encode()).hexdigest()


def _con_bloque_de_texto(png: bytes, clave: bytes, valor: str) -> bytes:
    """Inserta un bloque `tEXt` justo después de `IHDR`, que es donde la norma lo permite."""
    datos = clave + b"\0" + valor.encode("latin-1")
    bloque = struct.pack(">I", len(datos)) + b"tEXt" + datos
    bloque += struct.pack(">I", zlib.crc32(b"tEXt" + datos) & 0xFFFFFFFF)
    # Firma de 8 bytes y el IHDR completo: 4 de largo, 4 de tipo, 13 de datos y 4 de CRC.
    fin_ihdr = 8 + 4 + 4 + 13 + 4
    return png[:fin_ihdr] + bloque + png[fin_ihdr:]


def main() -> None:
    # Ruta absoluta y no el nombre suelto: es la que se ejecuta, y si falta, el error dice qué.
    rsvg = shutil.which("rsvg-convert")
    if rsvg is None:
        sys.exit("Falta rsvg-convert (librsvg). En macOS: brew install librsvg")
    # La entrada es el SVG del propio paquete, no algo que venga de afuera.
    png = subprocess.run(  # noqa: S603
        [rsvg, "--width", str(LADO), "--height", str(LADO), "--format", "png"],
        input=_ICONO_SVG.encode(),
        capture_output=True,
        check=True,
    ).stdout
    DESTINO.write_bytes(_con_bloque_de_texto(png, CLAVE, suma_del_svg()))
    print(f"{DESTINO.relative_to(RAIZ)}: {LADO}x{LADO}, SVG {suma_del_svg()[:12]}")


if __name__ == "__main__":
    main()
