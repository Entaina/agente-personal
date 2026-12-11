# Claude en la nube (beta)

Adaptación del coach a Claude sin carpeta local, en dos variantes: **Cowork**, en claude.ai, la app de Claude o el móvil, y **Claude Code en la nube** (claude.ai/code o la pestaña Code de la app), sin repositorio. La memoria vive en **un documento de Claude Docs** con una pestaña por archivo. El arranque va en las instrucciones de un Proyecto (Cowork) o en el primer mensaje de cada sesión (Claude Code). La revisión diaria es una tarea programada que corre en la nube. Los canónicos siguen siendo los archivos del repositorio, copiados como pestañas. Las pantallas y las herramientas cambian a menudo: comprueba la herramienta real antes de llamarla y no des por imposible algo que no has probado.

Es una versión **beta**. Para un directivo, la variante recomendada es Cowork: el arranque es automático. Si el usuario trabaja siempre en su ordenador, Claude Code con carpeta local (ver `AIOS/claude-code.md`) sigue siendo donde está probado el recorrido completo.

## Cómo trabaja

- **Archivos = pestañas de un documento.** Hay un solo documento de Claude Docs, «Coach», y cada archivo del coach es una pestaña cuyo nombre visible es su ruta relativa: «ME.md», «AIOS/mapa-contenido.md», «episodic/logs/2026-12-03.md». El nombre interno de la pestaña (`birthName`) no admite `/`: usa la ruta con `__` en lugar de cada `/` («AIOS__mapa-contenido.md»). Donde cualquier documento del coach diga «archivo», «carpeta», «crear» o «listar el árbol», entiende pestañas con ese nombre o con ese prefijo. Para listar el árbol, lee el documento: sus pestañas y el nombre de cada una. Una carpeta vacía (`projects/`, `areas/`, `knowledge/`, `episodic/logs/`) es solo un prefijo sin pestañas todavía: no crees pestañas para carpetas ni para `.gitkeep`. La única excepción es la pestaña contenedora «episodic» (abajo), sin contenido, que no cuenta como archivo al comparar con el repositorio.
- **Encontrar el documento.** Claude Docs no busca documentos por nombre, solo por su enlace. El enlace vive en las instrucciones del Proyecto (Cowork) o en el texto de arranque (Claude Code), y en la primera línea de la pestaña «ME.md». Si lo pierdes, pide al usuario que lo copie desde «Artefactos» en claude.ai. No crees un documento nuevo.
- **Herramienta.** Lee y escribe con las herramientas de Claude Docs (`read`, `update`, `batch`) y consulta su guía (`guide`) antes de la primera llamada de cada tipo. Una pestaña se edita de forma quirúrgica: cambia solo lo pedido y vuelve a leerla para comprobarlo. Una pestaña nueva se crea, se llena y se coloca con un solo `batch`.
- **Formato.** Claude Docs convierte el Markdown en bloques. Encabezados, listas, casillas, tablas, enlaces y bloques de código se conservan (exportados a Markdown salen idénticos), pero **el frontmatter YAML no**: el `---` inicial se vuelve una línea horizontal y las claves se funden en un título. Por eso, toda pestaña que lleve frontmatter (al copiar un archivo del repositorio o al crear una desde una plantilla: logs, proyectos, áreas, fichas, skills) lo lleva como un bloque de código `yaml` al principio, sin los `---`; léelo así: ese bloque es el frontmatter, con sus mismos campos (`status:`, `name:`…). Al comparar una pestaña con un archivo del repositorio o con un original de una migración, compara el contenido e ignora estas diferencias; no la des por personalizada solo por ellas.
- **Escrituras.** Nada impide que dos conversaciones escriban a la vez en el mismo documento. Lee la pestaña justo antes de escribir en ella y cambia solo lo necesario, con los guardas que pide la herramienta. Si te rechaza una edición porque el bloque cambió, vuelve a leer y respeta lo que haya.
- **Orden de las pestañas.** Primero «AGENTS.md», después «ME.md», los mapas y el resto por ruta. Todo lo de `episodic/` (logs, registro de sesiones, seguimiento de adopción) va como subpestañas de una pestaña «episodic», para que la bandeja no crezca sin fin. Esa pestaña contenedora se crea vacía la primera vez que haga falta.
- **Historial.** En **Claude Code en la nube** se pueden leer las sesiones anteriores (`list_sessions` y `list_events`), y la revisión diaria las usa. En **Cowork**, una conversación del Proyecto puede leer las anteriores con las herramientas de chats de claude.ai (`conversation_search`, `recent_chats`, `read_conversation`), pero **la tarea programada no las tiene**: la revisión diaria parte del registro de sesiones, y cada conversación completa ese registro con lo que se quedó sin apuntar en las anteriores (abajo).

## ¿En cuál estás?

Antes de instalar o de dar textos y pasos, averigua en qué variante estás **por las herramientas de historial**, no por otras señales:

- **Cowork**: la conversación está dentro de un Proyecto de claude.ai y tienes las herramientas de chats (`recent_chats`, `conversation_search`, `read_conversation`).
- **Claude Code en la nube**: la sesión está en claude.ai/code y tienes `list_sessions` y `list_events` (y `get_session`).

Tener una terminal, `create_trigger` o un enlace del documento que pase por claude.ai/code **no distingue** las variantes: Cowork también tiene terminal en la nube y puede programar tareas. Si no está claro, pregunta una sola vez: «¿Has abierto esta conversación dentro del proyecto «Coach» de claude.ai o en claude.ai/code?». Lo que cambia según la variante es dónde va el texto de arranque, de dónde aprende la revisión y cómo se crea la tarea programada; el texto de arranque es el mismo.

## Preparación

### Cowork

1. Comprueba que Claude Docs está activo (Ajustes → Capacidades; en Enterprise lo activa un propietario).
2. «Proyectos» → «Nuevo proyecto», con el nombre «Coach» y el «Coordinador del proyecto» desactivado. No añadas contexto: el agente no edita los archivos del proyecto, así que no sirven de memoria.
3. Dentro del Proyecto, una sesión nueva con el prompt de instalación del README. Las instrucciones del Proyecto se pegan al terminar la entrevista, cuando el instalador dé el texto de arranque con el enlace.

Si el ordenador del usuario está conectado a Claude, las sesiones del Proyecto pueden correr en él sin preguntar. Da igual: la memoria está en Claude Docs.

### Claude Code en la nube

1. En claude.ai/code o la pestaña Code de la app, una sesión nueva en el entorno por defecto, **sin repositorio**.
2. Pega el prompt de instalación del README. Al final, el instalador te da el texto de arranque para empezar cada sesión del coach.

### Texto de arranque

Va en las instrucciones del Proyecto (Cowork, fila «Instrucciones» → «Añadir» o «Editar») o como primer mensaje de cada sesión (Claude Code), con el enlace real del documento:

> Eres mi coach personal. Tu memoria vive en el documento de Claude Docs ENLACE_DEL_DOCUMENTO: cada archivo es una pestaña cuyo nombre es su ruta (por ejemplo, «ME.md» o «AIOS/mapa-contenido.md»). Al empezar, antes de responder, lee las pestañas «AGENTS.md», «ME.md», «AIOS/mapa-contenido.md», «AIOS/mapa-skills.md» y «AIOS/claude-nube.md» y sigue lo que dicen; donde hablen de archivos y carpetas, aplica esa última, que adapta todo a las pestañas. Si estás en Claude Code, pon a esta sesión un título que empiece por «Coach · » y anota su id en tu apartado del registro. Si estás en Cowork y puedes leer las conversaciones anteriores de este Proyecto, recoge en el registro las señales de las que aún no tengan su apartado. Cuando en esta conversación haya una decisión, un pendiente nuevo o resuelto, algo que contradiga lo que sabes o una preferencia, apúntalo en la pestaña del día «episodic/sesiones/AAAA-MM-DD.md» en la misma respuesta en que aparezca, antes de seguir con el resto, sin pedir permiso y sin anunciarlo. Cuando la conversación parezca terminada, ofrécete una vez, en una línea, a cerrarla; si acepto o te pido «cierra la sesión», repasa la conversación y completa esa entrada. Fuera de ese documento, no escribas nada sin que te lo pida.

## Instalación

- Lee el repositorio con las herramientas que tengas: `git clone --depth 1` en un directorio temporal si hay terminal (Claude Code en la nube), o la API de GitHub o los archivos `raw` (Cowork). Se excluyen los mismos archivos que en la instalación local y, además, `AIOS/integrations/`, que son programas que solo corren con carpeta local.
- Crea el documento «Coach» con la primera pestaña, «AGENTS.md», y **da el enlace al usuario en cuanto exista**, pidiéndole que lo guarde: sin enlace, el documento no se encuentra. Después crea el resto de pestañas, una por archivo, con el contenido tal cual como Markdown y el frontmatter como bloque `yaml`. Antes de crear, si el usuario ya tiene un enlace, lee ese documento y crea solo las pestañas que falten: así una instalación interrumpida se retoma sin duplicar.
- No hay importación de archivos: el contenido de cada pestaña se escribe dentro de la llamada. En la prueba, 40 pestañas (unos 220 KB) llevaron unos 18 minutos en 9 tandas, sin errores. Avisa al usuario de que tarda y de que puede tener que decir «sigue».
- Al terminar, compara la lista de pestañas con el árbol del repositorio y enséñaselo al usuario en una línea, con el enlace.
- Sigue después `INSTALL.md`: la entrevista y `ME.md` igual que en local, escribiendo en la pestaña «ME.md», cuya primera línea será «Documento del coach: ENLACE». El nombre de la cuenta no es el del usuario: pregúntalo como cualquier otro dato, una pregunta por turno.
- Rellena el texto de arranque con el enlace y dáselo en un bloque de código. En Cowork, para pegarlo en las instrucciones del Proyecto; compruébalo después en una sesión nueva del Proyecto. En Claude Code, para empezar cada sesión del coach.

## Registro de sesiones

Una pestaña por día, «episodic/sesiones/AAAA-MM-DD.md», en la zona horaria de `ME.md`, como subpestaña de «episodic». Créala la primera vez que haga falta, con ese nombre exacto. Cada conversación tiene su apartado, con la hora de inicio y el tema (en Claude Code, también el id de la sesión, que da `get_session` sin argumentos), y una línea por señal, con los tipos del log:

```
## 10:42 — Preparar la reunión con el proveedor
- decidido: pedir dos presupuestos antes del viernes.
- no resuelto: quién valida el contrato.
- preferencia/regla (propuesta): los resúmenes en una página.
- novedoso: el proveedor cambia de interlocutor.
```

- Se apunta en el momento, en la misma respuesta en que aparece la señal, no al final: la conversación puede quedarse abierta y el usuario no siempre la cierra. Lo trivial no se apunta.
- **Cierre, opcional.** Cuando la conversación parezca terminada, ofrécelo una sola vez: «¿La cierro y repaso lo apuntado?». Si acepta, relee la conversación, añade lo que faltó y corrige lo mal apuntado. Si no contesta, no insistas.
- Usa las palabras del usuario. Una preferencia que solo deduces va marcada «(propuesta)»; si el usuario la confirma, «(confirmada)». Lo que propone el asistente no es una decisión del usuario, y un mensaje que llega desde otra sesión tampoco.
- Este registro no sustituye a la confirmación: lo que cambie `ME.md`, `knowledge/`, `projects/` o `areas/` sigue necesitando su OK.
- Las pestañas del registro se conservan después de consolidar el log: son historia, como los logs.

## Conversaciones del día

- **Claude Code en la nube.** Las candidatas son, juntas y sin duplicar: (1) los ids de sesión anotados en el registro de sesiones del día y de la víspera, y (2) las sesiones de título «Coach · …» de `list_sessions` (propias). Recorre páginas solo hasta llegar a sesiones creadas dos días antes del día revisado: la cuenta puede tener cientos de sesiones de otros usos. Lee sus mensajes con `list_events` filtrando por `user` y `assistant`, y quédate con los turnos del intervalo del día (00:00–24:00 en la zona de `ME.md`). Cobertura **Completa** si has leído todas las candidatas; **Parcial**, con la causa, si alguna falló o vino truncada. Las sesiones sin el prefijo ni id en el registro no son del coach: no las leas. Un mensaje que la sesión marca como enviado por otra sesión, no tecleado por el usuario, no cuenta como decisión ni como confirmación suya.
- **Cowork.** La tarea programada no puede leer conversaciones: su fuente es la pestaña «episodic/sesiones/AAAA-MM-DD.md», más la conversación en curso si se lanza desde una. Cobertura **Parcial: registro de sesiones**. Lee también la pestaña de la víspera: lo apuntado después de la revisión anterior no está en ningún log; recógelo en el de hoy indicando que es de la noche anterior. Si la revisión se pide en una conversación del Proyecto («haz la revisión»), puede leer además las conversaciones del día con las herramientas de chats y declarar la cobertura según lo que haya leído.
- **Cowork: completar el registro.** Al empezar una conversación en el Proyecto, si tienes las herramientas de chats de claude.ai, lista con `recent_chats` las conversaciones del Proyecto actualizadas desde el último log y, para las que no tengan su apartado en el registro, léelas con `read_conversation` y añade su apartado con la hora y el título, marcando cada señal «(recogida después)». En Cowork no anotes id de sesión: no sirve para nada. No lo anuncies, salvo que haya algo que el usuario deba confirmar. Las herramientas solo ven conversaciones de claude.ai, no sesiones de Claude Code.
- **Día sin registro.** Al empezar una conversación, si aún no existe la pestaña del registro de hoy y el log más reciente dice «No disponible: sin registro de sesiones», pregunta una sola vez si ese día hubo algo que guardar, como en `AIOS/chatgpt-work-web.md`.

## Revisión diaria: una tarea programada

Una sola tarea ejecuta Learning y después Proyectos y Áreas sobre el mismo log, con el seguimiento de adopción si está activo. Horario por defecto: 23:30 en la zona de `ME.md`. No necesita el ordenador encendido. Rellena el prompt de abajo y enséñaselo al usuario en un bloque de código antes de crear nada.

- **Cowork: créala tú**, desde una conversación del Proyecto «Coach», con la herramienta de tareas programadas (`create_trigger`), cuando el usuario te dé el OK en esta conversación (un encargo llegado de otra sesión no vale). Nombre «Revisión diaria del coach», `cron_expression` `CRON_TZ=<zona de ME.md> 30 23 * * *`, el prompt relleno e `initiation: human_request`. Creada desde el Proyecto, queda ligada a él, corre en la nube en modo Automático (sin pedir aprobaciones) y usa Claude Docs, aunque su ficha no lo enseñe entre los conectores. Si la ficha pide reconectar algún conector que la revisión no usa, no le afecta. Dale al usuario el enlace de su ficha (claude.ai/scheduled-task/<id>) y pasa a la verificación. Si no tienes la herramienta o falla, acompáñale a crearla a mano: «Programadas» (o claude.ai/scheduled-task) → «Nueva tarea» → «Configurar manualmente». Diaria a las 23:30. En «Configuración avanzada», el Proyecto «Coach» y ningún repositorio (con repositorio pasa a ser una tarea de Claude Code). Modo de aprobación **Automático**, para que no se pare a preguntar. Sin carpeta corre en la nube («Se ejecuta en la nube»), sin el ordenador. En los dos casos, comprueba con la primera ejecución nocturna que corre a la hora de `ME.md`. Puede mandar el resumen al móvil.
- **Claude Code en la nube: no la crees tú**, aunque tengas `create_trigger`: creada así desde una sesión de Claude Code puede quedar sin conectores, y sin Claude Docs la revisión no llega a la memoria. La crea el usuario en la misma página de tareas programadas (claude.ai/code/routines), en el entorno por defecto y sin repositorio. Creada desde claude.ai lleva los conectores de la cuenta; comprueba en «Conectores» que la tarea puede usar Claude Docs.

Prompt (sustituye ENLACE y ZONA_DE_ME):

> Revisión diaria del coach. Mi memoria es el documento de Claude Docs ENLACE, con una pestaña por archivo. Lee las pestañas «AGENTS.md», «ME.md», los mapas y «AIOS/claude-nube.md». Ejecuta el Learning System según «AIOS/systems/learning-system.md» y después el Sistema Proyectos y Áreas según «AIOS/systems/proyectos-y-areas.md» sobre el mismo log, para el día de hoy en ZONA_DE_ME, tomando las conversaciones del día como indica «AIOS/claude-nube.md». Escribe solo la pestaña del log del día, la sección Pendientes de «ME.md» y, si el seguimiento de adopción está activo, sus pestañas «episodic/adopcion/…». Completa ambas fases antes de pedir validación y no apliques propuestas sin mi respuesta. Si no hay novedades ni propuestas pendientes, no me avises.

Las propuestas quedan en el log; el usuario las contesta en cualquier conversación del Proyecto (Cowork) o del coach (Claude Code).

No actives a la vez esta revisión y la de otra app sobre el mismo coach.

## Verificación

- En una conversación nueva, comprueba que lee `ME.md` y los mapas sin pedírselo.
- Lanza la tarea a mano («Nueva ejecución» o «Ejecutar ahora») y revisa que escribió el log del día con su cobertura y no tocó otras pestañas. Crear la tarea no demuestra que funcione; la primera noche confirma la hora.

Contrastado el 2026-12-03:

- **Claude Code en la nube** (entorno por defecto, sin repositorio, perfil ficticio). La sesión tiene Claude Docs, `list_sessions`, `list_events` y `create_trigger`, no carga ningún CLAUDE.md y su disco se borra. Los 40 archivos se copiaron a pestañas en unos 18 minutos, sin errores, con el contenido idéntico al exportarlo salvo el frontmatter. Con el texto de arranque como primer mensaje, el coach leyó las pestañas, se tituló «Coach · …» y apuntó en el registro una decisión, un pendiente y una preferencia (propuesta), con la hora de Madrid. Pidió permiso antes de tocar «ME.md». Una revisión lanzada como sesión nueva con el prompt de la tarea encontró la sesión del coach, la leyó entera, escribió el log como subpestaña y solo tocó Pendientes.
- **Cowork** (claude.ai, cuenta Team). Una conversación del Proyecto tiene `conversation_search`, `recent_chats` y `read_conversation` y leyó literalmente otra conversación del Proyecto; una ejecución de la tarea programada no tiene ninguna herramienta de historial. Con el texto de arranque en las instrucciones de un Proyecto, una sesión nueva leyó el documento sin pedírselo y citó otra conversación del día. Apuntó tres señales en el registro y, con el «sí, guárdala» de la usuaria, añadió la regla a «ME.md» y nada más. La tarea programada del Proyecto, lanzada a mano, corrió en la nube sin pedir aprobaciones y usó Claude Docs. Reescribió el log con las dos conversaciones, añadió un pendiente, dejó dos propuestas sin aplicar y puso en marcha el seguimiento de adopción en sus pestañas.

Después, con el texto de arranque que pide completar el registro y el apartado de una conversación borrado a propósito, una conversación nueva del Proyecto lo recuperó con `recent_chats` y lo marcó «recogido del historial del Proyecto», sin tocar nada más (con una redacción anterior de la regla: la marca «(recogida después)» y el corte «desde el último log» están sin probar). Sin contrastar todavía: que las herramientas de chats estén también en una conversación que corra en la nube (la probada corrió en el ordenador conectado), el móvil, una ejecución nocturna a su hora (y en qué zona), varias noches seguidas, una sesión de Cowork en la nube con el ordenador conectado, la actualización de un coach en la nube y qué pasa cuando el documento acumule cientos de pestañas.

Contrastado el 2026-12-09 (Cowork, cuenta Team, perfil ficticio, instalación desde el README con la rama de prueba):

- **Instalación completa en un Proyecto nuevo.** 41 de 41 pestañas en unos 16 minutos y la entrevista en 3 más, sin decir «sigue» y sin ventanas de permiso. Fallo encontrado y corregido después: el instalador se creyó en Claude Code en la nube por tener terminal y `create_trigger`, aunque tenía las herramientas de chats, y dio los pasos de Claude Code para la tarea. De ahí el apartado «¿En cuál estás?».
- **Uso con las instrucciones del Proyecto.** Una conversación nueva leyó el documento sin pedírselo y retó el planteamiento antes de responder, como pedía la preferencia. La decisión y el pendiente llegaron al registro solo al cerrar la sesión, no en la respuesta en que aparecieron. De ahí el cambio en el texto de arranque, sin volver a probar todavía.
- **Tarea programada del Proyecto.** Creada con «Configurar manualmente», sin repositorio y en modo Automático: «Se ejecuta en la nube». Claude Docs no sale en sus conectores, pero lo usa. Lanzada a mano, unos 2 minutos sin aprobaciones: log con cobertura «Parcial: registro de sesiones», un pendiente añadido, uno cerrado, una propuesta de proyecto sin aplicar, el seguimiento de adopción y el aviso al móvil. Una de sus escrituras falló y la repitió.
- **Tarea creada por el coach (11-dic).** Desde una conversación del Proyecto, con el OK de la usuaria, el coach la creó con `create_trigger` sin preguntar nada más: quedó ligada al Proyecto, en modo Automático y en la nube. Su ficha solo enseñaba un conector ajeno pendiente de reconectar. Lanzada a mano, en un minuto y medio y sin aprobaciones, leyó el documento, escribió el log del día con cobertura parcial y añadió un pendiente a «ME.md». En Claude Code en la nube no se ha probado.
- **Noches reales.** La tarea de la prueba del 3-dic corrió sola cada noche hasta el 8-dic, hacia las 23:39 de Madrid. En un día sin registro no escribió nada y lo explicó, sin crear un log vacío.

## Fuera de esta beta

En la nube no se copian `AIOS/integrations/`, `.claude/` ni `pokm/`. Sus entradas en los mapas no son huérfanas: no las retires ni las marques como error (`contenido-janitor` incluido), para que los mapas sigan coincidiendo con el repositorio en las actualizaciones.

- **pOKM** e **integración de Claude Code**: necesitan carpeta local. No los actives aquí.
- **Archivos del Proyecto** como memoria: el agente no puede modificarlos.
- **Google Drive como memoria**: el conector de Drive de Claude crea archivos, pero no reescribe su contenido.
- **OneDrive o SharePoint con el conector de Microsoft 365**: solo si la empresa ha activado sus herramientas de escritura.
- **Claude Code en la nube con repositorio privado**: es la variante más fiel (`CLAUDE.md` se carga solo y git guarda la historia), pero exige cuenta de GitHub, la app de Claude en un repositorio privado propio y empujar los cambios en cada sesión. Solo para perfiles técnicos; sin guía todavía.
- **Apagar la memoria propia de Claude**: sin probar en la nube. El coach no depende de ella.
