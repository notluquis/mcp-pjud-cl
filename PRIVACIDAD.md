# Privacidad

Qué datos pasan por este servidor, a quién llegan y qué queda guardado. Describe lo que hace el
código de este repositorio y nada más: cada afirmación de abajo se puede comprobar en `src/`, y
las que se pueden medir tienen un test que falla si dejan de ser ciertas.

Es un proyecto independiente, sin relación con el Poder Judicial de Chile. Esta página no
describe lo que hace el Poder Judicial con las consultas que recibe, ni lo que hace tu cliente
MCP con las respuestas.

## Qué datos procesa

- **Tu consulta.** Lo que pides al llamar una herramienta: rol o RIT, año, tribunal, el nombre
  y apellidos de un litigante, el RUT de una persona jurídica, fechas, el texto que buscas en
  la jurisprudencia.
- **Lo que el Poder Judicial responde.** Causas con nombres y RUT de las partes, muchas
  veces personas naturales; actuaciones, notificaciones, documentos en PDF y texto de
  sentencias. Son datos personales de terceros aunque vengan de una fuente pública.
- **Tu correo de contacto**, el de `MCP_PJUD_CONTACTO`.

## A quién llega cada cosa

| Qué | A quién |
|---|---|
| Tu consulta y tu correo de contacto | Al Poder Judicial, en `oficinajudicialvirtual.pjud.cl` y `juris.pjud.cl` |
| Las respuestas y los avisos de progreso | A tu cliente MCP, por stdio |

El correo viaja en el `User-Agent` de cada petición, junto con la versión del servidor. Es a
propósito: el Poder Judicial debe poder identificar y contactar a quien consulta.

Esos dos hosts son los únicos a los que el servidor se conecta. No hay telemetría, analítica,
servicio propio ni ningún otro tercero. `www.pjud.cl` aparece en el código sólo como la
cabecera `Referer` que acompaña a la primera petición, que va a `oficinajudicialvirtual.pjud.cl`.

Los avisos de progreso van en palabras ("consultando al Poder Judicial") y nunca llevan la
referencia de un documento.

## Qué guarda

**Nada en disco.** No hay base de datos, caché ni archivos. Cada respuesta se arma en memoria,
se devuelve y se descarta, y cada llamada abre su propia sesión con el Poder Judicial.

**La bitácora** escribe una línea por petición en el error estándar del proceso: el método, la
ruta sin parámetros, el código de estado y cuánto tardó. No lleva los parámetros de la URL, que
es donde viajan las referencias de documentos, ni los cuerpos, que es donde vienen roles,
nombres y RUT. Se baja o se apaga con `MCP_PJUD_BITACORA` (por ejemplo `WARNING`). El servidor
no la guarda: el error estándar lo recibe tu cliente MCP, y algunos lo escriben en sus propios
registros.

## Lo que queda fuera del servidor

Lo que la herramienta devuelve entra a la conversación de tu cliente MCP, y desde ahí rige lo
que ese cliente y el proveedor del modelo hagan con ella. Un ejemplo concreto: Claude Code
guarda en un archivo de la sesión todo resultado de texto de más de 50.000 caracteres y deja en
la conversación sólo la referencia a ese archivo
([documentación](https://code.claude.com/docs/en/mcp#raise-the-limit-for-a-specific-tool),
leída el 15 de diciembre de 2026). Un documento o una sentencia larga pueden pasar ese límite.

Si guardas lo que la herramienta devuelve, pasas a ser responsable del tratamiento de esos datos
bajo la Ley 21.719. Lo explica la sección de datos personales de
[`ACCEPTABLE_USE.md`](ACCEPTABLE_USE.md).

## Contacto

Para preguntas sobre esta página, abre un
[issue](https://github.com/notluquis/mcp-pjud-cl/issues). Si prefieres no hacerlo en público,
usa el [reporte privado](https://github.com/notluquis/mcp-pjud-cl/security/advisories/new) del
repositorio.
