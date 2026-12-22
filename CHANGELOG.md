# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).
Versionado según [SemVer](https://semver.org/lang/es/).

## Sobre el `0.` inicial

La versión mayor es `0`, y eso significa algo concreto: **la API pública puede cambiar sin
aviso entre versiones menores**. No se llegará a `1.0.0` hasta que se cumplan las tres
condiciones de la [hoja de ruta](https://mcp-pjud-cl.readthedocs.io/es/latest/roadmap.html):
más de una competencia verificada, esquema de salida estable, y varios meses sin que un
cambio de la Oficina Judicial Virtual rompa el parser.

Hay una razón adicional para no apurar el `1.0.0`: este software depende del HTML de un
tercero que puede cambiar cualquier día. Prometer estabilidad sería mentir.

## [No publicado]

### Cambiado

- Con `mcp` 2.4 las respuestas viajan como JSON sin sangría y el catálogo sin los títulos que el
  SDK generaba. Los datos y los nombres de campo son los mismos.

## [0.23.0] - 2026-12-15

### Agregado

- La primera respuesta de cada sesión, y una de cada 25 después, termina con un aviso que pide
  un aporte voluntario. `MCP_PJUD_YA_APORTE=1` lo apaga.

### Corregido

- El trabajo que publica en el registro de MCP permite `storage.googleapis.com`, adonde
  `proxy.golang.org` redirige los módulos.

## [0.22.0] - 2026-12-15

### Agregado

- Cada versión adjunta un paquete MCPB (`.mcpb`) que Claude Desktop instala al abrirlo y que
  pide el correo de contacto.
- Plugin de Claude Code con su mercado en este repositorio:
  `/plugin marketplace add notluquis/mcp-pjud-cl`.
- Cada versión se publica en el registro de MCP como `io.github.notluquis/mcp-pjud-cl`.
- `PRIVACIDAD.md`: qué datos pasan por el servidor, a quién llegan y qué no se guarda.

### Cambiado

- El servidor se niega a consultar si `MCP_PJUD_CONTACTO` trae uno de los correos de ejemplo
  de la documentación, o una plantilla sin completar como `${user_config.contacto}`. Si
  instalaste con un botón sin editar el correo, reemplázalo por uno tuyo.

### Corregido

- `obtener_actuaciones_receptor` ya no se cae en clientes que validan `format`: la hora se
  anuncia como `HH:MM:SS` sin zona horaria, igual que `hora_dispositivo` de la georreferencia.
- Un abogado ya no llega dos veces en `litigantes` por traer el poder en un solo cuaderno. La
  anotación sale del nombre y viaja en el campo nuevo `poder`.
- `obtener_texto_sentencia` dice cómo alcanzar las sentencias que no caben en la enumeración, y
  al faltar el texto nombra los campos que sí llegaron.
- La referencia decía que por stdio sólo se negocia la revisión 2025-11-25: un cliente que abre
  por `server/discover` negocia 2026-07-28, y Claude Code documenta que lo hace.
- La documentación atribuía el corte de 2.048 a "el cliente": era el de Claude Code hasta la
  v2.1.295. El tope del servidor no cambia.

## [0.21.0] - 2026-11-15

### Agregado

- Compatibilidad declarada y probada con Python 3.14 y 3.15, además de 3.13.

### Cambiado

- `pydantic` sube a 2.14.3, la primera con wheel de `pydantic-core` para Python 3.15.
- El servidor ya no anuncia `subscribe` ni `listChanged` en el carril moderno: no emite esos
  avisos. Exige `mcp` 2.3 o superior.

### Seguridad

- `pypdf` exige 6.21.4 o superior, la primera sin las vulnerabilidades conocidas al leer PDF.
  El lock fija 7.1.0, junto con `urllib3`, `certifi`, `soupsieve` y `opentelemetry-api` parchados.
- `httpx2` exige 2.12 o superior, la primera sin avisos publicados. El lock sube `truststore`
  a 0.10.5, que corrige una verificación de certificado que podía saltarse en macOS y Windows.

## [0.20.1] - 2026-08-30

### Corregido

- El mensaje del 404 en una ruta construida afirmaba que el sitio había cambiado, cuando puede
  ser una caída transitoria del host. Ahora separa el hecho (el código) de la hipótesis, acota
  la sospecha de caída al 404, nombra qué componente de la sesión falta, y alinea los docs.


## [0.20.0] - 2026-08-30

### Agregado

- `obtener_documento` entrega el TEXTO del documento, página por página, cuando el PDF trae
  capa de texto. Si no cabe en una respuesta se pide por tramos con el nuevo `desde_pagina`,
  que dice hasta dónde llegó y con cuál seguir.
- El texto respeta la disposición de la hoja y no el orden del flujo, así los encabezados
  tabulares de las actas de audiencia (quién es denunciante, quién denunciado) dejan de leerse
  desordenados. Medido contra documentos reales: lo paga con algo de inflación en los más
  chicos, donde no muerde el presupuesto.
- El documento informa la fecha que declara en su metadata, como proxy de la firma y dicha como
  dato del archivo, no como fecha oficial.
- Una página sin texto se separa en escaneo (trae imagen) y hoja en blanco (no trae ninguna),
  que antes se marcaban igual.
- La búsqueda por nombre consulta las dos grafías, con tildes y sin ellas, y las fusiona. El
  buscador de la plataforma distingue tildes y guarda el mismo apellido de las dos formas, así
  que antes buscar "Perez" perdía en silencio las causas de "Pérez".

### Corregido

- Con `mcp` 2.1 el modelo recibía "Error executing tool" sin el motivo: el SDK dejó de
  propagar el texto de cualquier excepción y ahora sólo viaja el de las que anticipa. Todo
  fallo de este servidor vuelve a llegar diciendo qué pasó, por herramienta y por recurso.

## [0.19.3] - 2026-08-26

### Corregido

- Una consulta lenta dejaba al servidor entero sin responder por minutos. Esperaba a la
  plataforma más de lo que el cliente lo espera a él, y como el turno de consulta es único, cada
  llamada siguiente se encolaba detrás de una respuesta que ya no tenía destinatario.

## [0.19.2] - 2026-08-26

### Corregido

- `obtener_georreferencia` decía traer la hora en exclusiva, y las actuaciones también la traen.
  Lo distinto es de dónde sale: una la escribió el tribunal, la otra la marcó el aparato.
- El aviso de la tilde decía que falta "la mitad" y sus propias cifras son 5 contra 25.
- `facetas` no decía que el valor hay que copiarlo de ESA misma búsqueda. El mismo campo publica
  valores que conviven, y uno traído de otra consulta puede no existir entre las coincidencias.
- El listado no avisaba de que `estado` viene en nulo en civil, que no lo publica.

## [0.19.1] - 2026-08-25

### Corregido

- `ministros` leía un campo Solr que el documento no trae, así que venía vacío siempre en
  suprema, el único buscador que dice publicarlo. Ahora llega, y como lista.
- El rango de fechas del buscador de fallos se pedía en DD/MM/AAAA y ese formato le hace
  responder un error y ninguna sentencia. Va en AAAA-MM-DD, y se rechaza antes de consultar.
- Una consulta que la plataforma rechaza se informaba como un cambio de estructura, que manda a
  mirar el sitio en vez de mirar lo que se pidió.
- La frase que dice qué buscador publica qué campo se podía leer al revés, como si los nombrados
  fueran los que lo traen en nulo.
- `cual` afirmaba que la sentencia con el razonamiento es la segunda del rol. Está medido que el
  orden se invierte entre roles: se elige por el resultado que la enumeración muestra, y sólo
  donde el buscador lo publica.

## [0.19.0] - 2026-08-25

### Agregado

- `buscar_jurisprudencia` devuelve `facetas`: cómo se reparten las coincidencias por corte de
  origen, libro o sala, según lo que cada buscador declare. Un rol de Corte de Apelaciones no es
  único a nivel nacional, y esto lo dice antes de leer nada.
- Y acepta `facetas` para acotar por esos valores. Los valores hay que copiarlos de una búsqueda
  sin filtrar: uno que no calce exactamente devuelve cero resultados, y ahí la herramienta se
  detiene en vez de entregar la lista vacía.

## [0.18.0] - 2026-08-25

### Corregido

- Cinco campos de una sentencia venían en cadena vacía donde no hay dato, y `ministros` en
  lista vacía, que decía que no firmó nadie. Ahora en nulo: la cadena vacía no es una respuesta.
- El detalle no avisaba que el panel de notificaciones llega vacío en causas cuya demanda sí se
  notificó, y una lista vacía se lee como que no se notificó a nadie.
- `obtener_texto_sentencia` prometía la extensión en palabras y páginas para decidir si vale
  pedir el texto, y hay buscadores que no la publican.
- El mensaje que pide elegir entre varias sentencias de un rol ofrecía "None palabras" donde el
  buscador no publica la extensión, que es justo el que más roles repetidos tiene.
- `cual` no decía de dónde sale su número. El buscador no las devuelve en el orden en que la
  prosa las nombra, así que elegir por ese orden entrega la sentencia que confirma en una línea.
- La búsqueda por nombre calza la tilde literal y campo por campo, y la plataforma guarda el
  mismo apellido de las dos formas: ninguna de las dos grafías devuelve todas las causas.
- `discrepancia_fechas` explicaba qué compara sólo en la descripción del campo, y el esquema de
  salida viaja sin prosa a propósito. Ahora lo dice el contrato de la herramienta.
- `condiciones_de_publicacion` no decía qué significa su nulo, que es lo mismo que en
  `coincidencias` y `ocultas`: ahí la plataforma cuenta el índice y no la consulta.
- `intentos` de la georreferencia no estaba documentado en ninguna parte que el modelo lea.
- Veintiséis frases enumeraban competencias con coma sola, que es lo que hizo leer "en
  apelaciones, penal" como un solo nombre compuesto. Ahora llevan la `y` antes de la última.
- El contrato decía que `intentos` viene en nulo cuando el sitio no publica esa columna, y el
  único nulo posible es que no haya georreferencia: si la hay y falta la cuenta, se levanta.
- El detalle decía que los escritos pendientes de proveer no están medidos, y se leen donde la
  plataforma los publica.

## [0.17.0] - 2026-08-25

### Corregido

- Una búsqueda cuya segunda página repetía la primera se daba por completa: llegaba al total
  que la plataforma declara y devolvía la mitad, sin pedir el resto. Va en la 0.16.0.
- `documento_referencia` decía que su duración no se midió, y su token declara una hora, igual
  que la del cuaderno y el doble que la del listado.
- `discrepancia_fechas` venía en falso donde no hay nada que comparar, y eso se lee como que
  las dos fuentes de la fecha concuerdan. Ahora va en nulo, y su descripción dice que NO
  compara contra `fecha_registro`.
- El detalle prometía "cuánto se debe y a qué fecha" en las liquidaciones de laboral, que no
  publican fecha: ahí no hay con qué saber cuál es la vigente.
- El listado de una búsqueda por nombre devolvía una fila por litigante que coincide, todas
  idénticas: quien contara filas se equivocaba por el número de partes que calzan. Ahora se
  entrega una por causa.
- `condiciones_de_publicacion` viene en nulo donde su desglose cuenta el índice completo y no
  la consulta, igual que `coincidencias` y `ocultas`.
- Las búsquedas por nombre, RUT y fecha mandaban el texto `None` en el campo del tribunal
  cuando la competencia no lo usa, en vez del cero que el sitio emite. La plataforma no da
  error con eso: devuelve un listado vacío, que se lee como que la causa no existe.
- Si la plataforma respondía "no hay resultados" a mitad de un recorrido de páginas, la
  búsqueda devolvía lo acumulado sin avisar, y esa lista parcial se leía como completa. Ahora
  se levanta, salvo en la primera página, donde no encontrar nada sigue siendo una respuesta.
- La Historia de cobranza entregaba nueve filas de más: la plataforma repite algunos trámites
  con las columnas de etapa y trámite en blanco, y venían como actuaciones distintas. Una de
  ellas tampoco podía reconocerse como actuación del ministro de fe.
- Un aviso de la plataforma con una tilde literal llegaba degradado, y uno con una secuencia
  de escape a medias tumbaba la petición con un error sin clasificar.
- Un valor ilegible en el panel de georreferencia salía como error crudo en vez de decir que
  la estructura cambió.
- Un PDF que sí se abrió se informaba como "no se pudo abrir" cuando ninguna de sus páginas
  legibles traía texto y alguna no se dejó leer.
- Cuatro frases afirmaban que sólo cobranza publica las liquidaciones y las diligencias del
  ministro de fe, y laboral también las publica. Quien litigara en laboral concluía que en su
  causa esos paneles no existen.
- El detalle prometía `fecha_diligencia` en cobranza y ahí la plataforma no la publica: la
  frase mandaba a computar un plazo con un dato que nunca está.
- `tipo` no decía qué va en cobranza ni en laboral, ni qué letras acepta cada una, y están
  medidas. Y mandaba a buscar en penal con el nombre del libro, donde la plataforma exige el
  código y con el nombre devuelve un listado vacío.
- Cuando `piezas_exhorto` y `causa_es_exhorto` vienen los dos en nulo, la descripción ahora
  dice qué significa en vez de mandar a mirar un campo igual de nulo.
- `obtener_texto_sentencia` elegía en silencio cuando un rol trae más de una sentencia, y
  podía devolver la de reemplazo (que confirma en una línea) en vez de la de casación (que
  trae el razonamiento). Ahora se detiene, las enumera y hay que elegir con `cual`.

## [0.16.0] - 2026-08-24

### Agregado

- Los argumentos de conjunto cerrado de las tres plantillas se completan: `competencia` en
  `computar-plazo` y `revisar-causa`, y `buscador` en `verificar-cita`. Cada una ofrece las
  suyas y no la unión.

### Corregido

- El servidor importaba un tipo desde `mcp_types`, que no está entre sus dependencias y hoy
  entra de prestado por `mcp`: ahora sale del módulo del SDK que lo reexporta.
- La pista de frescura iba sólo en `tools/list`, así que las plantillas, los recursos y sus
  direcciones seguían saliendo con `ttlMs: 0`, o sea "vuelve a traerlo siempre". Ahora la llevan
  todos los catálogos cacheables menos `resources/read`, que queda fuera a propósito.
- En cobranza el desplegable de cuadernos se llama distinto, así que toda causa de esa
  competencia se leía como si tuviera uno solo: una con cuaderno de apremio venía a medias y
  con cara de completa.
- Las afirmaciones de la hoja de ruta sobre lo que el SDK no trae quedaron atadas a sus
  fuentes: `mcp` no tiene techo de versión y una actualización podía volverlas falsas con la
  suite entera en verde.
- Pedir un cuaderno ahora comprueba que la página que llegó sea la que se pidió, y se detiene
  si no lo es en vez de entregar el mismo cuaderno dos veces con dos nombres.

## [0.15.1] - 2026-08-24

### Corregido

- Un `ConnectTimeout` decía haber esperado 360 segundos cuando el techo de conexión son 15, o
  sea daba justo el diagnóstico temporal que el mensaje existe para dar bien.
- `MCP_PJUD_BITACORA` vacía o mal escrita impedía que el servidor arrancara. Ahora cae a `INFO`
  y lo avisa.
- Las plantillas emitían la competencia tal como llegó, así que con espacios armaban una llamada
  que el cliente rechaza.
- La guía decía que la bitácora fue inalcanzable "hasta la 0.15.0", y fue hasta la 0.14.0: el
  cambio de versión reemplazó un dato histórico.

## [0.15.0] - 2026-08-24

### Agregado

- Tres plantillas que la persona invoca desde su cliente: `computar-plazo` presenta las dos
  fechas separadas, `revisar-causa` enumera qué panel vino en NULO por competencia y cuál
  vacío, y `verificar-cita` informa `ocultas` y `no_entregadas` sin dar por inexistente lo que
  la búsqueda no devolvió.
- La bitácora sale por el error estándar, con lo que tardó cada petición y lo que se esperó por
  el ritmo. Se ajusta con `MCP_PJUD_BITACORA`, que por defecto va en `INFO`.
- El catálogo viaja con una pista de frescura de una hora en vez de declararse rancio al
  instante, así que un cliente que la respete deja de traerlo entero en cada arranque.
- El servidor se presenta con un icono propio, que viaja como `data:` URI en el saludo y no como
  una dirección que haya que ir a buscar a otro host.
- El argumento `competencia` de la plantilla `pjud://documento` se completa por
  `completion/complete` con las competencias que publican documentos.
- Cada petición se avisa por el canal de progreso del protocolo antes de salir, con en qué paso
  va y cuántos se prevén. Sin eso, una cadena de minutos era indistinguible de un cuelgue y los
  clientes la cortaban por su propio reloj.

### Corregido

- `obtener_actuaciones_receptor` devolvía una lista vacía cuando la búsqueda no encontraba la
  causa, que es el mismo valor que una causa sin actuaciones de receptor. Ahora se distingue, y
  su descripción dice qué significa cada uno.
- La referencia no tabulaba `ResultadosTruncados` ni `CausaNoEncontrada`, así que quien conecta
  esto no tenía qué hacer con ninguna de las dos.
- Una cancelación del cliente se tragaba y la cadena seguía consultando al Poder Judicial para
  una respuesta que ya nadie podía recibir. Ahora se propaga.
- Las plantillas comparaban la competencia sin normalizar, así que con `"Civil"` no avisaban que
  faltaba el `tribunal`, y mandaban el código que esa competencia no usa.
- Leer una causa de dos cuadernos costaba una petición de más: el recorrido volvía a pedir el
  cuaderno que la respuesta del detalle ya traía desplegado. Eran seis contra la plataforma
  donde `RAFAGA_MAXIMA` está dimensionada para cinco, que es lo que la documentación decía.
- Un detalle que marcara dos cuadernos como desplegados a la vez dejaba uno sin pedir y
  entregaba la respuesta sin sus actuaciones. Ahora se levanta.
- Un timeout llegaba al modelo como `Error executing tool listar_cortes: timed out`, sin los
  segundos ni qué hacer. Igual los 5xx, los 404 y un combo que contestaba HTML donde prometía
  JSON: las cuatro ahora dicen que esperar no prueba una ausencia.
- El techo de espera decía en su comentario ser "el doble del peor medido" y eran 240 segundos
  contra 177 medidos, o sea 354. Sube a 360 y hay un test que fija la regla.

## [0.14.0] - 2026-08-24

### Agregado

- Una instantánea de todo lo que el servidor promete por el protocolo, comparada en cada
  corrida: un cambio de contrato falla hasta que alguien lo mire y lo apruebe regenerándola.

### Corregido

- El error de causa ambigua decía "ninguna corresponde" cuando correspondían todas, repetía el
  mismo rol una vez por causa encontrada, y mandaba a corregir el libro en competencias donde
  `tipo` es la letra del rol. Ahora nombra dónde elegir y con qué parámetro, y en suprema, que
  no se acota por ninguno, dice que ahí no hay parámetro con que elegir.
- Elegir la causa levantaba `KeyError` con una competencia escrita en mayúscula, en vez del
  error de ambigüedad que dice qué falta.
- La búsqueda por rol decía que omitir `tribunal` "AMPLÍA los resultados". El rol se numera por
  juzgado: una sesión lo omitió por eso y recibió 43 causas de 43 personas por preguntar por una.
- Las búsquedas mandaban al detalle sin la competencia, que asume civil; desde penal, que no
  tiene detalle; y a repetir un tribunal que la fila publica por su nombre y el detalle exige
  por código.
- El esquema afirmaba que sin `tribunal` la llamada falla por ambigüedad también en apelaciones
  y suprema, donde ese código no acota nada.
- El rol se publica de tres formas y el esquema nombraba dos: en suprema no lleva nada adelante
  y `tipo` va vacío, y la descripción pedía una letra.
- La directiva decía que nada prueba una ausencia dos líneas después de decir que
  `georreferenciado: false` sí la prueba donde la columna existe, y que `true` no prueba lo
  contrario se decía sólo en la herramienta de civil.
- La referencia del listado decía caducar a la media hora: medido está que su JWT declara
  1.800 segundos, no que la plataforma lo rechace ahí. Son tres tokens y la documentación
  contaba dos.
- Tres encabezados de la hoja de ruta declaraban un estado que dejó de ser el real: la sección
  de jurisprudencia decía "hecho parcialmente" sin nada pendiente, la de documentos no declaraba
  estado, y la de penal abría diciendo "sigue sin mapear" cuando la decisión ya estaba tomada.

### Cambiado

- La directiva del servidor bajó de 3.770 a 1.959 bytes y ahora cabe entera en los 2.048 que el
  cliente deja: el corte se llevaba el nulo de `ocultas`, la cita no verificada y el régimen de
  consultas. Lo que salió se mudó a la herramienta que lo necesita.
- `tribunal` y `corte` traen una descripción por papel: acotar una búsqueda, buscar por rol, o
  identificar la única causa que la herramienta devuelve. Antes las seis herramientas
  compartían la de las búsquedas de nombre.
- Las cuatro búsquedas dicen qué campos publica una sola competencia y que la historia y las
  partes están en `obtener_detalle_causa`. Eso vivía en la prosa del esquema de salida, que
  dejó de viajar.
- El catálogo que viaja pesaba 104.475 caracteres y ahora cabe holgado en el presupuesto: los
  esquemas de salida van sin la descripción de cada campo, y `obtener_detalle_causa` ya no
  anuncia esquema. Sobre el 10% de la ventana del cliente las definiciones se difieren en
  silencio, y una sesión cargó 10 de las 14 herramientas sin saber que le faltaban.
- La descripción de `obtener_detalle_causa` bajó de 2.390 a 2.042 bytes, porque el cliente
  corta en 2.048 sin avisar y lo que se pierde es el final.
- La referencia publicada sigue trayendo la descripción de cada campo de salida, incluida la de
  `obtener_detalle_causa`: es el lugar donde ahora se puede leer.
- El servidor se registra como `mcp-pjud-cl` y ya no como `pjud`: es el nombre del repositorio,
  que es lo que alguien busca para saber qué es esto. Quien lo tenga instalado con el alias
  viejo sigue funcionando; para cambiarlo hay que reinstalarlo con el nombre nuevo.
- La referencia decía que este servidor habla la revisión `2026-07-28` del protocolo, y por
  stdio, que es como lo levantan todos los clientes documentados, negocia `2025-11-25`.

## [0.13.1] - 2026-08-23

### Corregido

- La documentación afirmaba tres cosas que el código dejó de hacer hace versiones: que la
  columna `Anexo` no se puede pedir, que sólo civil está verificada, y que faltaban buscadores
  por medir. Ninguna era cierta.
- La directiva que viaja en el protocolo advertía sobre `ocultas` en cero y no sobre el nulo,
  que es lo que llega en seis de los siete buscadores. Nulo no es cero: ahí no se puede saber.

### Agregado

- El estado de cada buscador y de cada competencia sale de `docs/estado-de-verificacion.yml`:
  lo que no se expone tiene que decir por qué, y eso lo comprueba CI contra el código.
- Cuarenta huecos de pruebas cerrados con testing de mutación. **Ninguno era una falla
  publicada**: el código hacía lo correcto y nada lo comprobaba, así que lo que cambia es qué
  puede romperse sin que la suite se entere.
- Las tablas de rutas de documento y de estado se generan desde el código, y los ejemplos JSON
  de la documentación se comparan contra el modelo.

### Decidido

- Los diez buscadores de fallos quedan medidos, y los tres que no se exponen es por decisión:
  penales y extranjería publican un dato de una persona en cada fila, y líneas
  jurisprudenciales entrega temas y no sentencias.
- La hoja de ruta separa lo que le queda a este servidor, que espera datos y no trabajo, de lo
  que sale de su superficie y sería otro proyecto.

## [0.13.0] - 2026-08-23

### Agregado

- `buscar_jurisprudencia` acepta cuatro buscadores más: **Civiles**, **Cobranza**, **Familia**
  y **Salud CS**. Con ellos ocho de los diez están medidos y siete se exponen.
- El rol de Civiles lleva la letra del tipo de causa y su origen es un juzgado y no una corte;
  el de Salud CS es el único de los nuevos con la forma de suprema, con corte, sala y recurso.
- `buscar_jurisprudencia` acepta `desplazamiento`: la coincidencia 251 dejó de ser
  inalcanzable, y el tope lo ponía este cliente y no la plataforma.
- `obtener_documento` dice CUÁLES páginas traen texto, por tramos, y entrega los marcadores del
  archivo y cuánto mide su página. Todo sale de la lectura del PDF que ya se hacía, así que no
  cuesta una consulta más.
- Un PDF cifrado deja de informarse con el mismo mensaje que uno truncado: lo que le falta es
  una contraseña que este servidor no tiene.

### Decidido

- El buscador de fallos **penales** queda fuera, medido y no expuesto, por lo mismo que el
  detalle de las causas penales: sus caratulados llegan con el nombre del imputado.

### Corregido

- Una ruta de buscador que no existe devolvía 200 con la página de OTRO buscador, y sus
  búsquedas contestaban ese corpus. Ahora se compara el identificador contra lo medido.
- Una página de PDF que no se dejaba leer hacía que el documento entero se informara como
  ilegible. Ahora se cuenta aparte y el resto se describe igual.
- Nueve afirmaciones de la documentación que el código contradecía, entre ellas dos
  contradicciones de una página consigo misma: la ruta de documento que estaba a la vez medida y
  nunca ejecutada, y el rechazo de penal explicado por falta de medición después de haberla
  medido.
- Doce de los veintitrés paneles del detalle no pasaban por el arnés que comprueba que un cambio
  de columnas del sitio no corra el mapeo en silencio, entre ellos los cinco de litigantes. La
  lista de paneles ahora se deriva de `COMPETENCIAS` y un guardia se pone rojo si alguno queda
  sin cubrir.
- Siete de las veintisiete rutas de documento se pidieron de verdad contra la plataforma, en las
  cinco competencias, y antes era una. Las veinte que faltan esperan una causa que las ofrezca.
- La hoja de ruta no contaba las tres últimas versiones y describía el estado de hace tres
  publicaciones. Un guardia nuevo exige que toda versión publicada tenga su sección.
- Cuántos buscadores están medidos y cuántos se exponen: cinco lugares decían cifras viejas,
  entre ellos `AGENTS.md`, que es lo que otro agente lee como instrucción. Un guardia nuevo
  barre las dos cuentas en toda la prosa y en el código.
- `ocultas` viene en nulo en seis de los siete buscadores expuestos y la referencia decía que
  en dos de tres, así que un cero en `civiles` se leía como "no hay nada reservado".
- El parámetro `rol` de `buscar_jurisprudencia` se describía como el rol ante la Corte Suprema,
  y es el del buscador que se consulte.
- La referencia decía que la columna `Anexo` **no se puede pedir**, y `obtener_anexos_escrito`
  existe desde la 0.10.0. La tabla de campos de esa misma página ya explicaba cómo pedirla.
- Cuatro cifras que el código contradecía: los paneles de anexo ofrecidos y medidos, las rutas
  de documento de civil, y por qué quedan fuera los buscadores sin medir.
- Cinco páginas decían que sólo civil está verificada, incluidas `AGENTS.md` y la de soporte.
  Son seis buscables y cinco con detalle desde la 0.4.0, y ahora un guardia barre esa frase.
- Las rutas de anexo que faltan por medir eran once y la documentación decía doce, en dos
  frases de la misma página.
- La directiva que viaja en el protocolo advertía sobre `ocultas` en cero y no sobre el nulo,
  que es lo que llega en seis de los siete buscadores. Nulo no es cero: ahí no se puede saber.

## [0.12.0] - 2026-08-22

### Agregado

- El detalle lee tres paneles más: los escritos pendientes y la liquidación de laboral, y las
  causas agregadas de suprema. De ninguno se ha visto una fila en sesenta y una causas, así que
  sus columnas salen del encabezado: `SIN_FILAS_OBSERVADAS` los nombra y la referencia lo
  advierte.

## [0.11.0] - 2026-08-22

### Agregado

- El detalle de una causa laboral trae `diligencias`, con el oficio despachado y el que volvió.
  Que falte el segundo es el dato de que el oficio todavía no vuelve.
- El detalle de una causa de cobranza trae `diligencias`, el panel donde vive de verdad el
  ministro de fe. Su fecha viene **nula** cuando el sitio imprime el epoch `31/12/1969`, que es
  el valor cero y no una diligencia de ese día.
- El detalle de causa trae `escritos_pendientes` en civil: los escritos presentados que el
  tribunal todavía no resuelve, con su fecha de ingreso, quién los presentó y con qué pedir el
  documento y sus anexos. La lista vacía significa que no queda nada por proveer.
- Queda medida la ruta de anexos de un escrito por resolver, `anexoCausaSolEscritoCivil.php`,
  que sólo ese panel ofrece: son cuatro paneles de anexo pedibles.
- El detalle de una causa de la Corte Suprema trae `causa_de_origen`, la causa de la Corte de
  Apelaciones desde la que subió el recurso. La corte llega por su nombre, así que para
  consultarla hay que resolver el código con `listar_cortes`.

### Corregido

- La referencia enumeraba menos paneles de los que el detalle trae, y decía que los escritos no
  están medidos cuando ya se leen. Ahora un guardia la compara contra los campos del modelo.
- Tres nombres reales de personas seguían en las fixtures versionadas, invisibles para los
  cuatro guardias porque venían en mayúscula y minúscula o con un sufijo entre paréntesis. Se
  reemplazaron, y hay un guardia nuevo que mira la COLUMNA en vez de la forma del texto.

## [0.10.0] - 2026-08-22

### Agregado

- `listar_audios_audiencia` dice qué audios de audiencia tiene la causa y con qué enlace se
  bajan. **No trae los archivos**: entrega los enlaces para que la persona los abra.
- El detalle de causa trae `audio_referencia`, que además de servir para pedir el listado dice
  que hubo audiencia grabada. Sólo laboral está medida.
- Queda medido el detalle de las causas penales: se abre por `unificado`, no por la ruta que
  lleva el nombre de la competencia, y ésa responde 200 con los paneles vacíos. La medición y
  sus trampas quedan en la documentación de verificación.
- `obtener_anexos_escrito` trae los documentos que un escrito acompañó, que son un canal
  distinto del de la resolución y hasta ahora no se podían pedir. Tres paneles ofrecidos y
  otros cuatro medidos sin ofrecer, porque su referencia no cuelga de un folio.
- Cada actuación trae `anexo_ruta` y `anexo_referencia`, que es con qué se piden sus anexos.
  Nulas donde el folio no tiene anexo o donde su panel no está medido.

### Decidido

- El detalle de las causas penales **queda fuera de alcance**, después de medirlo y no antes.
  Penal sigue siendo buscable, que es lo que ya estaba; lo que no se expone es el contenido de
  la causa.

### Corregido

- El detalle combinado se anunciaba como "todo lo que la respuesta publica" y deja nueve
  paneles sin leer, distintos en cada competencia. Ahora su contrato dice cuáles, y que los
  anexos y los audios cuestan una petición aparte.
- La hoja de ruta explicaba la falta de penal con un diagnóstico que resultó falso, y no
  nombraba ni los anexos ni los audios.
- `verificacion` nombraba seis de las veinticinco rutas de documento que el servidor acepta.
- Pedir una georreferencia de una competencia que no la ofrece, o sin referencia, levantaba
  `EstructuraInesperada`, que la referencia documenta como "la plataforma cambió, reportar".
  Son errores de la llamada y ahora levantan `ValueError`, como el resto.

## [0.9.0] - 2026-08-22

### Agregado

- Un arnés que rompe cada cifra de la documentación y exige que algún test se caiga. `mutmut`
  muta el código y nada mutaba lo medido, que es lo que este proyecto publica.

### Corregido

- El rechazo de `obtener_actuaciones_receptor` en cobranza explicaba una razón falsa: decía que
  la Historia nunca nombra receptores y los nombra tres veces. Se rechaza igual, y el mensaje
  ahora dice por qué de verdad.
- La referencia decía "las once herramientas MCP" en su descripción publicada, y son doce desde
  la 0.8.0.
- La hoja de ruta presentaba como exacto un producto que no lo es: diez sentencias de 25.473
  caracteres son más de 250.000, no 250.000.
- Dos hooks cierran el ciclo de la revisión: uno la pide a Codex y a Gemini después de cada
  `git push` que llega al remoto, y otro avisa antes de terminar el turno cuando hay hallazgos
  sin mirar. Los dos revisores se disparan al abrir el pull request y nunca en un push.
- Los workflows que corren la suite clonan la historia completa. Sin ella la publicación se
  caía al etiquetar.

## [0.8.0] - 2026-08-21

### Agregado

- Campo `tiene_anexo` en cada actuación y en cada pieza de exhorto: la columna `Anexo` del
  detalle es un segundo canal de documentos del que no se leía ninguna celda. Se declara aunque
  todavía no se pueda pedir, porque un escrito entregaba su PDF y dejaba el anexo sin nombrar.
- Herramienta `obtener_georreferencia`: dónde y cuándo el ministro de fe registró que practicó
  una diligencia. Trae la única hora del proyecto, que es una tercera fuente para contrastar la
  fecha que corre los plazos.
- Campo `no_entregadas` en el resultado de `buscar_jurisprudencia`: cuántas coincidencias
  visibles quedaron fuera porque `filas` acota cuántas se piden. `ocultas` sólo cubre lo que la
  plataforma reserva, y viene en nulo en dos de los tres buscadores.

### Cambiado

- `tiene_documento` ya no se anuncia como "trae documento descargable": con `documento_ruta`
  en nulo la celda abre un modal cuyo endpoint no está medido, así que verdadero no garantiza
  que este servidor pueda traerlo.
- La referencia y la directiva ya no dan a entender que `ocultas` en cero signifique lista
  completa. Una búsqueda de 400 coincidencias con `filas` en 10 devolvía diez sentencias sin
  nada que dijera que había 390 más.
- El bloque de configuración que se pega en el cliente MCP se genera desde un solo lugar: eran
  cuatro copias que sólo diferían en la clave externa.
- Cada página publicada declara de qué trata, y la portada nombra sus dos lecturas en vez de
  hablarle sólo a quien va a computar un plazo.
- La hoja de ruta se partió en tres: lo medido va a `verificacion`, el ecosistema a
  `ecosistema`, y queda un plan de versiones. Los anclajes que publicaba se conservan.

### Corregido

- **`georreferenciado: false` no probaba que la diligencia no se georreferenciara.** En
  suprema significa que la competencia no publica la columna. Quien haya informado una
  ausencia de georreferencia sobre una causa de suprema con 0.7.0 o anterior tiene que
  revisarlo: el art. 9 inc. 3 de la Ley 20.886 la vuelve alegable.
- **`docuN.php` y `docuS.php` estaban al revés.** `docuS.php` es la resolución y `docuN.php`
  el escrito, así que `documento_ruta` nombraba el tipo equivocado.
- `obtener_georreferencia` deja de ofrecerse en `penal`, donde no puede existir una referencia
  que pedir, y distingue "no publica la columna" de "no está medida".

## [0.7.0] - 2026-08-20

### Agregado

- Campos `documento_ruta` y `documento_referencia` en las actuaciones: con qué pedir el
  documento. Antes sólo se decía que existía.
- Herramientas `listar_cortes` y `listar_tribunales`: los códigos que las búsquedas exigen y
  que antes había que saberse de memoria.
- Campos `piezas_exhorto` y `causa_es_exhorto` en el detalle: qué le mandó el tribunal de
  origen a una causa exhortada, y si la causa es un exhorto o no.
- Herramienta `obtener_documento`: el archivo de una actuación. Uno chico viaja entero y uno
  grande como enlace, así que el expediente completo no gasta el contexto de la conversación.
- Un PDF sin capa de texto se declara escaneo y se entrega igual, sin transcribirlo. Uno
  mixto dice cuántas de sus páginas traen texto, porque las otras no se pueden citar.
- Diagramas en la documentación: qué panel publica cada competencia, los tres estados de un
  campo del detalle, la cadena de peticiones y qué activa la detención total.

### Corregido

- El estado de la parte en laboral llegaba siempre nulo: el sitio lo publica como icono y no
  como texto. Ahora viaja la clase del icono, sin interpretar.
- Un panel de materias con encabezados y cero filas se publicaba como lista vacía, que se lee
  como que la causa no litiga nada.

## [0.6.0] - 2026-08-20

### Agregado

- Campo `exhortos` en el detalle de causa civil: qué causas despachó este tribunal a otro, con
  el rol y el tribunal destino donde viven esas actuaciones.

### Cambiado

- La lectura combinada del detalle se ejercitó por primera vez contra la plataforma real. La
  cuenta de peticiones ahora dice si incluye las dos que abren la sesión: son cuatro sin ellas
  y seis con ellas.

## [0.5.1] - 2026-08-20

### Agregado

- La rama `estadisticas` guarda una foto diaria del tráfico, que GitHub retiene sólo catorce
  días, y publica un resumen legible al abrirla.

### Corregido

- Un corte de conexión no activaba la detención total: un cortafuegos que rechaza a nivel de
  red no manda un 403, corta la conexión, y eso llegaba como error de transporte. ([#34])
- El cortafuegos también rechaza con HTTP 200, mandando un desafío de F5 BIG-IP APM en vez de
  la página. Se tomaba por bueno y el fallo aparecía recién en la petición siguiente. ([#34])
- Las estadísticas de tráfico dejaban de contar las descargas pasadas las 30 versiones
  publicadas, porque la consulta no paginaba.

## [0.5.0] - 2026-08-20

### Agregado

- Herramienta `obtener_detalle_causa`: historia, litigantes, notificaciones, liquidaciones y
  materias de una sola cadena de peticiones, recorriendo todos los cuadernos.
- Litigantes en las cinco competencias con detalle mapeado, y materias en laboral. Los
  litigantes traen RUT de personas naturales.
- La liquidación del crédito en cobranza: cuánto se debe y a qué fecha. El monto viene en dos
  campos, uno en pesos para calcular y otro con el texto tal como aparece en el expediente.
- Campo `causa_encontrada`: distingue una causa que no aparece de una competencia que no
  publica ese panel. Antes las dos respondían con todo en nulo.

### Cambiado

- **Se retiran `obtener_historia_causa`, `obtener_notificaciones_causa` y
  `obtener_liquidaciones_causa`**: pasan a ser campos de `obtener_detalle_causa`. Preguntar las
  cuatro cosas de una causa con dos cuadernos costaba dieciséis peticiones y ahora cuesta
  cuatro, más las dos que abren la sesión.
- Un panel que la competencia no publica viaja en nulo y no en lista vacía: "acá no se informa"
  y "no ocurrió" son cosas distintas.

### Corregido

- La portada listaba dos de las ocho herramientas y decía "ambas", así que además de
  incompleta afirmaba que eso era todo.
- Insertar o reordenar una columna en el sitio corría los datos sin que nada avisara. Los
  encabezados ahora se comparan por cantidad y posición.
- `tests/test_resistencia.py`: deforma las fixtures como podría deformarlas la plataforma y
  exige el fallo ruidoso. Dieciocho de sus cuarenta y cinco casos pasaban en silencio.

## [0.4.0] - 2026-08-19

### Agregado

- Herramienta `obtener_notificaciones_causa`: las notificaciones de la causa con sus fechas,
  medida en `civil`, `cobranza` y `laboral`. Incluye las NO practicadas, que se distinguen por
  `estado`: una fila pendiente no hizo correr ningún plazo.
- Cobranza publica la fecha de notificación y la de trámite por separado, y difieren: una carta
  midió tres días. Donde la competencia no la publica, `fecha_notificacion` va nula y no
  copiada de la de trámite.


## [0.3.0] - 2026-08-17

### Agregado

- Herramienta `obtener_historia_causa`: todas las actuaciones de una causa, no sólo las del
  ministro de fe, recorriendo todos los cuadernos. ([#28])
- Detalle de causa en `suprema`, `apelaciones` y `laboral`, con fixture real de cada una. ([#28])
- Campos `estado`, `sala`, `correlativo` y `anio_tramite` en las actuaciones. ([#28])

### Corregido

- En Cortes de Apelaciones se abría la primera causa del listado, que puede ser otra: el mismo
  rol existe en varios libros. Ahora hay que indicar el libro en `tipo` y, si queda ambiguo, se
  levanta en vez de elegir. ([#29])
- El esquema MCP describía `tipo` como "letra del rol", sin mencionar el libro. ([#29])

### Seguridad

- El anonimizador borra las consultas SQL que la plataforma imprime en una celda del detalle de
  Cortes de Apelaciones. ([#28])

## [0.2.1] - 2026-08-17

### Agregado

- Rama `stable`, que apunta a la última versión publicada y es lo que la documentación
  recomienda instalar. Antes la instalación no fijaba referencia y seguía la rama principal.
  ([#26])

### Corregido

- La búsqueda por rol no funcionaba en `suprema`, `apelaciones` ni `penal`: faltaba el campo
  propio de cada una (`conTipoBus`, `conTipoBusApe` y `radio-groupPenal`). ([#26])
- El servidor MCP se presentaba sin versión en `server/discover`. ([#26])
- El User-Agent se identificaba como `mcp-pjud/0.1` ante el Poder Judicial. Ahora sale del
  paquete instalado. ([#26])
- El README y la guía recomendaban fijar `@v0.1.0`, una etiqueta que nunca existió. ([#26])
- Las notas de publicación salían en inglés. Ahora se arman desde este archivo. ([#26])
- Seis datos que se escribían a mano en dos lugares quedan comparados contra su fuente: versión
  de Python, nombre de la variable de entorno, licencia, revisión del protocolo MCP, cuenta de
  buscadores y descripción del servidor. ([#26])

## [0.2.0] - 2026-08-17

Primera versión publicada. La `0.1.0` quedó documentada pero nunca llegó a tener etiqueta, así
que su enlace apuntaba a una publicación que no existía.

### Agregado

- Búsqueda de causas en las seis competencias: se suman `laboral`, `cobranza`, `penal`,
  `suprema` y `apelaciones`. ([#20], [#21], [#24])
- Herramientas `buscar_causa_por_nombre`, `buscar_causa_por_rut_juridica` y
  `buscar_causa_por_fecha`. La segunda es la única vía para empresas. ([#11], [#21])
- Herramientas `buscar_jurisprudencia` y `obtener_texto_sentencia`, sobre el Buscador Unificado
  de Fallos. ([#15], [#21])
- Buscadores de Corte Suprema, Cortes de Apelaciones y Laborales en jurisprudencia. ([#21], [#24])
- Paginación en las cuatro búsquedas. Al exceder el tope levanta excepción en vez de recortar
  la lista en silencio. ([#12])
- Validación de campos antes de consultar, mapeada probando cada combinación contra el sistema
  real. ([#11])
- Con qué acotar cada búsqueda depende de la competencia: `tribunal`, `corte` o nada. ([#24])
- Separación explícita entre saber leer una competencia y haberla verificado. ([#20])
- Acuerdo de contribución ([CLA.md](CLA.md)) redactado contra la Ley 17.336.
- Instalación sin clonar con `uvx --from git+...`, con pestañas por cliente. ([#7], [#8])
- Documentación consumible por agentes: cada página se publica también en Markdown.
- El esquema de cada herramienta se genera desde el servidor al construir la documentación.
- Publicación automática al empujar una etiqueta `v*`, con inventario de dependencias.
- Chequeo de tipos con `ty`, reglas de seguridad y fechas en el linter, y verificación de
  formato en CI.
- Testing de mutación con mutmut, fuzzing con Atheris y pruebas de propiedades con Hypothesis.
- OpenSSF Scorecard, CodeQL con `security-extended`, análisis de los propios workflows con
  zizmor y bloqueo del tráfico saliente en CI. ([#4], [#19])
- Un test impide publicar RUT de personas naturales en el repositorio. ([#17], [#18])

### Cambiado

- El control de ritmo pasa de intervalo plano a balde de fichas: una ráfaga de hasta 4
  peticiones y después una cada 5 segundos. El promedio sostenido no cambia. ([#20])
- La espera máxima de una respuesta sube de 30 a 240 segundos, medida contra el buscador de
  fallos. ([#24])
- Todas las acciones de CI fijadas por SHA de commit en vez de etiqueta.
- Los archivos de comunidad se mueven a `.github/`. ([#8])

### Corregido

- Cobranza prometía actuaciones de ministro de fe leyéndolas de la tabla de Historia, donde no
  están: viven en un panel aparte que este proyecto todavía no lee. ([#22])
- El intervalo entre peticiones se reiniciaba en cada llamada de herramienta, porque el
  contador era del cliente y no del proceso. ([#14])
- La detención tras un bloqueo no alcanzaba a las llamadas en cola. ([#13])
- Las fechas centinela que la plataforma imprime cuando el campo está vacío ya no se devuelven
  como fechas reales. ([#21])
- Una fila del listado con el control de detalle ilegible se saltaba en silencio. ([#13])
- El parser levanta excepción cuando la tabla de Historia trae encabezados y cero filas.
- Un aviso de captcha quedaba clasificado como error de parámetros, o sea reintentable. ([#6])
- Un `assert` acotaba un tipo en código de producción, y bajo `python -O` desaparece. ([#6])
- Las peticiones que mueren por timeout quedan en la bitácora, con estado 0. ([#21])
- El esquema anunciaba al modelo competencias que el cliente rechaza. ([#20])
- Las fixtures traían 87 JWT de la plataforma. ([#9])
- El piso de `mcp` decía `>=1.12` y el código usa `MCPServer`, que existe desde la 2.0.

## [0.1.0] - 2026-08-16

Primera versión. Cubre lo mínimo que justifica el proyecto: exponer las actuaciones del
receptor con la fecha de diligencia correcta.

### Agregado

- Herramienta MCP `obtener_actuaciones_receptor`: actuaciones del ministro de fe con
  `fecha_diligencia` y `fecha_registro` como campos separados, en ISO 8601.
- Herramienta MCP `buscar_causa_por_rit`.
- Recorrido de **todos los cuadernos** de la causa. La interfaz web muestra uno a la vez;
  leer sólo el que viene por defecto omitía el requerimiento de pago y el embargo del
  cuaderno de apremio.
- Campo `discrepancia_fechas`: se reporta cuando las dos fuentes de fecha del sitio no
  coinciden, en vez de elegir una en silencio.
- Campo `georreferenciado`: se expone siempre, también cuando está ausente. Su falta puede
  ser jurídicamente relevante (art. 9 inc. 3 de la Ley 20.886).
- Directiva operativa expuesta por el campo `instructions` del protocolo MCP, para que
  cualquier cliente reciba la distinción entre ambas fechas antes de llamar nada.
- Anotaciones `readOnlyHint` y `destructiveHint=false` en ambas herramientas.
- Intervalo mínimo de 5 segundos entre peticiones, no configurable hacia abajo.
- Detención total ante 403 y 429, sin reintento.
- Fallo ruidoso ante estructura desconocida: excepción, nunca lista vacía.
- Bitácora de peticiones en memoria.
- 39 tests contra HTML real, sin red.

### Decisiones que conviene conocer

- **Sin navegador.** Se midió que el filtro de la plataforma actúa sobre el string del
  User-Agent y no sobre la huella TLS, así que ni Playwright ni impersonación TLS aportan
  nada. HTTP plano con user agent identificable.
- **Fechas en ISO 8601** y no en formato chileno: `06/09/2026` es ambiguo para quien lea la
  salida, y confundir día con mes acá cuesta un plazo.
- **`corte` sin valor por defecto**, porque fijarla produce falsos negativos al excluir
  causas radicadas en otra jurisdicción.
- **Prefijo de rutas y token derivados en caliente** desde el HTML: se verificó que el token
  rota en cada sesión. Hardcodearlo habría roto veinte rutas a la vez.

### Limitaciones conocidas

- Sólo competencia **civil** verificada. Las otras seis se rechazan en vez de adivinar sus
  parámetros.
- Las causas reservadas no aparecen en la consulta pública.
- Sin paginación: se procesa el primer resultado de la búsqueda.

[No publicado]: https://github.com/notluquis/mcp-pjud-cl/compare/v0.23.0...HEAD
[0.23.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.23.0
[0.22.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.22.0
[0.21.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.21.0
[0.20.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.20.1
[0.20.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.20.0
[0.19.3]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.19.3
[0.19.2]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.19.2
[0.19.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.19.1
[0.19.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.19.0
[0.18.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.18.0
[0.17.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.17.0
[0.16.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.16.0
[0.15.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.15.1
[0.15.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.15.0
[0.14.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.14.0
[0.13.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.13.1
[0.13.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.13.0
[0.12.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.12.0
[0.11.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.11.0
[0.10.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.10.0
[0.9.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.9.0
[0.8.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.8.0
[0.7.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.7.0
[0.6.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.6.0
[0.5.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.5.1
[0.5.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.5.0
[0.4.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.4.0
[0.3.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.3.0
[0.2.1]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.2.1
[0.2.0]: https://github.com/notluquis/mcp-pjud-cl/releases/tag/v0.2.0
[0.1.0]: https://github.com/notluquis/mcp-pjud-cl/commit/506b5b7
[#4]: https://github.com/notluquis/mcp-pjud-cl/pull/4
[#6]: https://github.com/notluquis/mcp-pjud-cl/pull/6
[#7]: https://github.com/notluquis/mcp-pjud-cl/pull/7
[#8]: https://github.com/notluquis/mcp-pjud-cl/pull/8
[#9]: https://github.com/notluquis/mcp-pjud-cl/pull/9
[#11]: https://github.com/notluquis/mcp-pjud-cl/pull/11
[#12]: https://github.com/notluquis/mcp-pjud-cl/pull/12
[#13]: https://github.com/notluquis/mcp-pjud-cl/pull/13
[#14]: https://github.com/notluquis/mcp-pjud-cl/pull/14
[#15]: https://github.com/notluquis/mcp-pjud-cl/pull/15
[#17]: https://github.com/notluquis/mcp-pjud-cl/pull/17
[#18]: https://github.com/notluquis/mcp-pjud-cl/pull/18
[#19]: https://github.com/notluquis/mcp-pjud-cl/pull/19
[#20]: https://github.com/notluquis/mcp-pjud-cl/pull/20
[#21]: https://github.com/notluquis/mcp-pjud-cl/pull/21
[#22]: https://github.com/notluquis/mcp-pjud-cl/pull/22
[#24]: https://github.com/notluquis/mcp-pjud-cl/pull/24
[#26]: https://github.com/notluquis/mcp-pjud-cl/pull/26
[#28]: https://github.com/notluquis/mcp-pjud-cl/pull/28
[#29]: https://github.com/notluquis/mcp-pjud-cl/pull/29
[#34]: https://github.com/notluquis/mcp-pjud-cl/issues/34
