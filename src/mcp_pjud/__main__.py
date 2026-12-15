"""Arranque como `python -m mcp_pjud` o como archivo suelto.

Existe por el paquete MCPB, cuyo manifiesto exige un `entry_point` que sea un archivo. Un
anfitrión que lo ejecute directo en vez de usar `mcp_config` correría `server.py` como script,
y ahí sus imports relativos revientan antes de arrancar. Acá el import es absoluto: el paquete
ya está instalado en el entorno que arma `uv run`.
"""

from mcp_pjud.server import main

if __name__ == "__main__":
    main()
