# INSTALL — prompt de instalación del coach

> **Si eres el usuario**: sigue el README. Este archivo se lee desde el repositorio y no se copia a tu carpeta.

La estructura del coach ya está en esta carpeta. Conserva sus mapas, skills, sistemas y plantillas. Instálalo conmigo en cuatro pasos. Si retomas una entrevista interrumpida, conserva lo ya respondido y no vuelvas a copiar archivos ni a crear tareas existentes.

## 1. Entrevístame

**Una sola pregunta por turno.** Tres temas, sin un mínimo de preguntas ni repreguntas obligatorias:

1. Nombre, rol, empresa y ubicación; puedo explicar en una frase qué hago. Con la ubicación, confírmame la zona horaria que deduces («¿tu hora es la de Ciudad de México?»): el coach la usa para fechar el día y programar la revisión.
2. Cómo quiero llamarte (por ejemplo, «Coach» o «Aria»).
3. Cómo me gusta trabajar: tono, cuándo desafiarme y cuándo acompañarme, qué evitar.

Aprovecha lo que ya haya contado; no vuelvas a pedirlo. Puedo responder en libre o decir «siguiente». No amplíes ahora la entrevista con mi día a día detallado, interlocutores, herramientas, crecimiento ni gaps. Si detectas huecos de contexto útiles para acompañarme —por ejemplo, mi rol sin aclarar o qué tareas hago con frecuencia—, recógelos en Pendientes para ir completándolos en próximas sesiones, cuando venga al caso. No conviertas toda la lista de temas en un cuestionario pendiente ni repitas información que ya conozcas. Si pido no tratar un tema, respétalo y no lo anotes para insistir después.

## 2. Rellena ME.md

Completa la presentación, Quién soy y Preferencias con mis respuestas. Escribe la línea `Zona horaria` con el identificador IANA confirmado (por ejemplo, `America/Mexico_City`). Si no la confirmo, deja `Europe/Madrid` y añade a Pendientes «Contexto por completar: confirmar mi zona horaria». Si omito un dato, usa «No indicado» o una frase que no lo afirme; no lo inventes. Si salto el nombre del asistente, usa «Asistente». No dejes marcadores de plantilla sin resolver.

`Goals` es opcional: conserva los objetivos que haya expresado espontáneamente; si no hay ninguno, escribe «Sin objetivos definidos por ahora». No me pidas definirlos para terminar. Los sistemas solo contrastan mi trabajo con objetivos que yo haya declarado.

En Pendientes recoge los asuntos que yo haya dejado abiertos o aceptado retomar y los huecos de contexto detectados durante la instalación. Formula estos últimos como preguntas por conocer, con el prefijo «Contexto por completar»; por ejemplo, «Contexto por completar: conocer mis tareas más frecuentes». No los presentes como compromisos, objetivos ni tareas que yo deba ejecutar, ni inventes sus respuestas. Conserva los pendientes existentes al retomar la instalación y evita duplicados. Si no hay asuntos abiertos ni huecos relevantes, escribe «Sin pendientes». Conserva las Reglas; ajústalas solo si mis respuestas las matizan. Enséñame el resultado, incluidos esos huecos, antes de guardarlo: «¿guardo?».

## 3. Configura el entorno y la revisión

Lee `AIOS/entornos-locales.md` y comprueba la carpeta, el acceso al historial y las herramientas de programación disponibles.

- **Claude Code**: sigue `AIOS/claude-code.md`. Si falta Python, instalarlo es un paso de esta instalación y lo haces tú, con el OK del usuario; Git no se instala. La petición de instalación local fija el alcance de proyecto: muestra la vista previa del adaptador y aplica con la autorización correspondiente, sin volver a preguntar un alcance ya elegido. Comprueba las skills y el hook en una sesión nueva. Explica `/coach-review` a demanda y pregunta si creas la tarea programada local de la revisión diaria, como indica `AIOS/claude-code.md`; necesita la app de escritorio. `/loop` depende de la sesión abierta y no se declara nocturna permanente.
- **Cowork**: ahora mismo no lo recomendamos, porque tiene problemas para leer las sesiones anteriores. En una instalación nueva, díselo al usuario en una frase y sugiere Claude Code; si prefiere seguir en Cowork, continúa. Configura una sola tarea con la revisión conjunta de ese documento, a las 23:30 por defecto, en mi zona horaria de `ME.md`.
- **ChatGPT Work / Codex en la app local**: si la instalación es nueva y estás en el modo Work de ChatGPT, recomiéndale al usuario en una frase pasarse a Codex, en la misma app de escritorio: es donde hemos probado el recorrido completo del coach, incluidas la lectura de conversaciones anteriores y la revisión programada. Para cambiar, abre esa misma carpeta en Codex, elige trabajar localmente (sin worktree) y pide «retoma mi instalación leyendo INSTALL.md del repositorio»; lo copiado y lo respondido se conservan. Si no puedes saber en qué modo estás, pregúntaselo. Si prefiere seguir en Work, continúa sin insistir. En los dos, configura la revisión conjunta descrita en ese documento, a las 23:30 por defecto, en mi zona horaria de `ME.md`, y trabaja en esta carpeta permanente.
- **ChatGPT Work en la nube (beta)**: si no hay carpeta local y trabajas sobre las Páginas de un Espacio, sigue `AIOS/chatgpt-work-web.md`: cada archivo de estas instrucciones es una Página titulada con su ruta y la carpeta es el Espacio. No apliques aquí la recomendación de pasarse a Codex del punto anterior, que es para la app con carpeta local. Comprueba que el Proyecto tiene memoria Predeterminada, «Acceso al espacio» habilitado y las instrucciones de arranque de esa guía; si faltan, dale al usuario el texto y los pasos. Explícale en una frase que el coach aprende de lo que apunta en el registro de sesiones durante cada conversación, porque aquí no puede releerlas. Para la revisión diaria, prepara el prompt de la guía con mi zona horaria de `ME.md` (23:30 por defecto) y pídeme que abra un chat nuevo en modo Work dentro del Proyecto y lo pegue: la tarea vive en el chat donde se crea. No ofrezcas el pOKM ni la integración de Claude Code.
- **Amazon Quick (app de escritorio)**: sigue `AIOS/amazon-quick.md`. Dale al usuario el texto del agente Coach con la ruta real para que lo cree en Customize → Agents, y comprueba que lo ha publicado y marcado como predeterminado (Make default). Después, desde un chat con Coach, configura una sola rutina conjunta dentro de su jornada, con el equipo encendido y Quick abierto. En la versión web de Quick no hay carpeta local: explica que el coach no se puede instalar ahí y no lo simules.

**Este paso no se salta**: en todos los entornos pregunta si creas la tarea de la revisión diaria («¿Creo la tarea de la revisión diaria?»), propón el horario, explica qué revisaré por la mañana y créala con mi OK. Busca tareas existentes antes de crear ninguna. Si digo que no, dime que la revisión queda a demanda y apúntalo en Pendientes para ofrecérmela más adelante. Si falta una capacidad, explica cuál: la memoria puede quedar instalada para uso manual, pero la automatización queda pendiente y no se declara operativa. No actives otra revisión en una segunda app sobre la misma carpeta sin resolver cuál será la responsable.

**Memoria propia de la app (recomendación, no requisito).** Recomienda en una frase apagarla: el coach ya es la memoria del usuario, y una segunda memoria en la app reparte su contexto en dos sitios, uno de ellos atado a esa app. Antes de apagar nada, propón revisar lo que la app recuerda y traer al coach, con su OK y pieza por pieza, lo que siga valiendo (a `ME.md` o `knowledge/`). Los pasos los da el usuario en la app; tú no los simules ni declares hecho lo que no puedas comprobar. Si dice que no, respétalo y no insistas.

- **Claude (Claude Code y Cowork)**: en Settings → Your Claude, «Manage» junto a «Your memory» para verla y copiarla; después apagar «Generate memory from chats» y elegir «Reset memory» (la borra, incluidas las memorias de proyectos) o «Pause memory» (la conserva sin usarla). En cuentas de empresa puede controlarlo el administrador. En **Claude Code**, además, la memoria automática propia (archivos en `~/.claude/projects/…/memory/`) compite con el coach: ofrece apagarla para esta carpeta añadiendo `"autoMemoryEnabled": false` a `.claude/settings.json`, conservando todo lo demás, con su OK. Si ya guardó algo, enséñaselo antes por si quiere traerlo al coach.
- **ChatGPT (Work local y Codex)**: en Settings → Personalization → Memory, «Manage» para ver lo guardado; después «Delete and turn off memory» en el menú «•••» del resumen de memoria o, si no aparece, apagar «Reference saved memories» y «Reference chat history». En workspaces de empresa puede controlarlo el administrador. **Codex** tiene una memoria local aparte, apagada de serie: si el usuario la activó, recomiéndale desactivar «Enable Codex memories» en Settings → Personalization.
- **ChatGPT Work en la nube**: de momento no recomiendes apagarla (el Proyecto del coach necesita la memoria Predeterminada y no está probado sin ella); propón solo revisar lo que recuerda y traer al coach lo que valga.
- **Amazon Quick**: no hay nada que recomendar por ahora.

## 4. Prueba

Ejecuta el mismo flujo de revisión una vez con el usuario delante, usando esta conversación como material disponible. Genera el primer log, enseña la cobertura real de las fuentes y las propuestas. Ejecuta también la revisión de proyectos aunque no haya proyectos nuevos.

Si hay propuestas, deja que apruebe o descarte alguna y comprueba el resultado. **Cero propuestas es válido**: no inventes una para completar la instalación. En ese caso basta con enseñar el log y explicar que hoy no hay cambios que validar.

Verifica que `CLAUDE.md` y `AGENTS.md` contienen exactamente las mismas instrucciones. Comprueba después, en una sesión nueva, que se lee el archivo de arranque del entorno (`CLAUDE.md` en Cowork y Claude Code, `AGENTS.md` en GPT, en Quick, `AGENTS.md` en un chat nuevo con el agente Coach y, en ChatGPT Work en la nube, la Página «AGENTS.md» en un chat nuevo del Proyecto), `ME.md` y los mapas. Si esa sesión no carga las instrucciones, informa de que el arranque queda pendiente; no declares la instalación completamente verificada. La prueba manual no demuestra que la ejecución programada disponga de las mismas herramientas: deja esa comprobación pendiente hasta revisar su primera ejecución. En Cowork puedes usar «Run now» si existe; en GPT usa la acción disponible o la interfaz, sin inventar un parámetro de ejecución; en Quick y en ChatGPT Work en la nube, programa una ejecución única a pocos minutos vista.

El pOKM (el mapa de sus documentos, `AIOS/systems/pokm.md`) no forma parte de la instalación: salvo en ChatGPT Work en la nube, donde no está disponible, menciónalo en una frase al terminar, como algo que puede pedir cuando quiera («haz el mapa de mis documentos»), sin activarlo.

---

Español de España, tuteo y explicaciones para un perfil no técnico. El funcionamiento del coach se describe en Markdown y usa las herramientas de cada entorno. Cowork, GPT, Quick y ChatGPT Work en la nube no necesitan scripts adicionales; el pOKM, si se activa, usa el Python del equipo cuando lo hay. Claude Code añade el adaptador Python local descrito arriba, sin servicios externos ni herramientas de otra app.

Empieza la entrevista cuando estés listo.
