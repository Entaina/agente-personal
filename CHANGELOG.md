# Changelog

Todos los cambios relevantes del coach se anotan aquí. El formato sigue [Keep a Changelog](https://keepachangelog.com/es/) y el versionado es [Semántico](https://semver.org/lang/es/) (`MAYOR.MENOR.PARCHE`).

Este archivo cuenta **qué** cambió en cada versión. **Cómo** aplicarlo a una instalación existente vive en `migrations/<versión>.md`, que `UPDATE.md` ejecuta en orden al actualizar. Ni este archivo ni las migraciones se copian a tu carpeta — se leen desde el repositorio, igual que `INSTALL.md`.

Las secciones de cada versión usan el vocabulario de las migraciones — **Añadido**, **Cambiado**, **Retirado**, **Migrado** (cambios de sitio o de forma que conservan el contenido) y **Repo** (solo repositorio) — cuyas reglas exactas define `UPDATE.md`. El marcador `AIOS/VERSION.md` lo fija el propio proceso de actualización al completar cada versión; al actualizar nunca se copia del repositorio.

Regla de oro de la actualización: **nunca toca contenido tuyo** — `ME.md`, `projects/`, `areas/`, `knowledge/`, `episodic/` ni `pokm/` — y **nunca borra** skills ni entradas que tú hayas creado. Solo añade y modifica lo que aquí se lista. Una operación **Migrado** puede mover o reformatear también skills tuyas, pero conservando su contenido íntegro y siempre con tu OK: migrar no es borrar.

## [2.11.0] - 2026-12-11

El coach te ayuda a ordenar lo que llevas. Pídele «revisa mis áreas y proyectos y propónme cómo organizarlos» y te enseña una tabla con lo que hay, dónde iría y por qué: áreas nuevas, subáreas, proyectos que cambian de área, fusiones y lo que pasa a carpeta. Solo mueve lo que apruebes, fila a fila. La revisión diaria también te propone un reajuste cuando lo ve en tus archivos o en el día (un área con más de cinco proyectos abiertos, proyectos sin área que van a lo mismo, dos áreas que se pisan, material nuevo de un proyecto que aún es un solo archivo), como mucho uno por noche. Dos reglas nuevas: un proyecto o un área es un archivo hasta que tiene material propio, y entonces pasa a carpeta con su ficha en `README.md`; y un área puede tener subáreas, de un solo nivel, marcadas con `area:`. La actualización no mueve nada tuyo. Cómo actualizar, en `migrations/2.11.0.md`.

### Cambiado

- `AIOS/skills/project-manager/SKILL.md` — subáreas, archivo o carpeta, y el modo «Reorganizar la cartera»: tabla de propuesta, aplicación por partes con firma, rechazos de fondo a `AIOS/propuestas-descartadas.md` y tope de una docena de cambios.
- `AIOS/skills/project-learner/SKILL.md` — quinta detección, el reajuste de la estructura, solo con señal comprobable y una por noche.
- `AIOS/skills/project-janitor/SKILL.md` — audita proyectos y áreas en archivo o en carpeta, el `area:` de las subáreas (un nivel), duplicados archivo/carpeta y carpetas sin `README.md`.
- `AIOS/systems/proyectos-y-areas.md` — subáreas, archivo o carpeta y las dos vías de reorganizar.
- `AIOS/Templates/area-template.md` — campo `area:` para el área madre de una subárea.
- `AIOS/mapa-contenido.md` y `AIOS/mapa-skills.md` — lo anterior en las entradas de `projects/`, `areas/` y las skills; una sola entrada en el mapa por proyecto o área en carpeta.

### Repo (no se aplica a tu carpeta)

- README — cómo pedir la reorganización y la forma de `projects/` y `areas/`.
- Tests — originales 2.10.1 de la migración y su comprobación; casos de comportamiento de la reorganización.

## [2.10.1] - 2026-12-11

En Cowork, el coach crea él mismo la revisión diaria desde una conversación del proyecto «Coach», cuando le das el OK, y te da el enlace de su ficha. Hasta ahora tenías que crearla tú a mano en «Programadas»: se probó el 11-dic que la tarea creada por el coach queda ligada al proyecto, corre en la nube sin pedir aprobaciones y usa Claude Docs. La vía manual sigue como respaldo. En Claude Code en la nube no cambia nada: la tarea la sigues creando tú. Si ya tienes la revisión creada, no hagas nada. Cómo actualizar, en `migrations/2.10.1.md`.

### Cambiado

- `AIOS/claude-nube.md` — en «Revisión diaria», Cowork: el coach crea la tarea con su herramienta de tareas programadas tras el OK del usuario en la misma conversación, con la vía manual como respaldo; Claude Code en la nube sigue creándola el usuario. En la verificación, la prueba del 11-dic.

### Repo (no se aplica a tu carpeta)

- README e INSTALL — en Cowork, el coach crea la revisión diaria y se lanza una vez con «Ejecutar ahora».
- README — en «Claude en la nube (beta)», cómo sacar una copia del coach como carpeta: pedírselo al coach en una conversación del proyecto devuelve un ZIP con un `.md` por pestaña en su ruta, porque el «Exportar» de Claude Docs junta todas las pestañas en un solo archivo.
- Tests — originales 2.10.0 de la migración y su comprobación.

## [2.10.0] - 2026-12-10

El coach funciona en beta en Claude en la nube, desde claude.ai, la app de Claude o el móvil, sin carpeta en tu ordenador. Tu memoria vive en un documento de Claude Docs, con una pestaña por archivo. Hay dos variantes: Cowork, con el arranque en las instrucciones de un proyecto, y Claude Code en la nube, sin repositorio, con el arranque al empezar cada sesión. La revisión diaria es una tarea programada que corre en la nube. En Cowork, la revisión aprende de lo que el coach apunta en un registro de sesiones mientras hablas, porque la tarea programada no puede releer las conversaciones; cada conversación nueva completa ese registro con lo que se quedó sin apuntar. En Claude Code en la nube, la revisión lee además las conversaciones enteras. Si usas el coach en local o en Microsoft 365 Copilot, no cambia nada: solo recibes la guía nueva. En ChatGPT Work en la nube se corrige la revisión diaria, que no dejaba guardar el seguimiento de adopción: el coach te dirá cómo editar la tarea. Cómo actualizar, en `migrations/2.10.0.md`.

### Añadido

- `AIOS/claude-nube.md` — guía de Claude en la nube: el documento de Claude Docs con una pestaña por archivo y el frontmatter como bloque `yaml`, cómo saber en qué variante estás (por las herramientas de historial, no por la terminal), la preparación del proyecto, el texto de arranque (que pide apuntar cada señal en la misma respuesta en que aparece), la instalación, el registro de sesiones, cómo se leen las conversaciones del día en cada variante y cómo se completa el registro en Cowork, la revisión diaria como tarea programada, la verificación y los límites.

### Cambiado

- `AIOS/entornos-locales.md` — Claude en la nube en el alcance, con su fuente de conversaciones (las sesiones del coach en Claude Code; el registro de sesiones en Cowork) y su programación.
- `AIOS/mapa-contenido.md` — entrada de la guía nueva; el registro de sesiones (`episodic/sesiones/`) y su excepción en las reglas de escritura, también para Claude en la nube.
- `AIOS/chatgpt-work-web.md` — el prompt de la revisión diaria deja escribir el seguimiento de adopción.

### Repo (no se aplica a tu carpeta)

- README — instalación en Claude en la nube, con su prompt; tabla comparativa de lo que ofrece cada plataforma; Cowork con carpeta local sigue sin recomendarse.
- INSTALL — paso 3, memoria propia de la app, prueba y pOKM para Claude en la nube.
- UPDATE — en Claude en la nube, la carpeta es el documento y cada archivo, una pestaña.
- Tests — originales 2.9.2 de la migración y su comprobación; la prueba de los originales de 2.8.0, que otra con el mismo nombre dejaba sin ejecutar; casos de comportamiento de Claude en la nube.

## [2.9.2] - 2026-12-01

El seguimiento de adopción (beta) viene activado: la revisión diaria deja la nota de cómo trabajas con la IA salvo que lo desactives. La primera vez te lo dice, y basta con «desactiva el seguimiento de adopción» para apagarlo; si ya lo habías apagado, sigue apagado. Generar la nota no es enviarla: se queda en tu carpeta y solo sale si la envías tú. En Microsoft 365 Copilot no cambia nada. Va como parche y no como versión menor por decisión de entaina, aunque cambia lo que hace el coach por defecto. Cómo actualizar, en `migrations/2.9.2.md`.

### Cambiado

- `AIOS/skills/nivel-adopcion/SKILL.md` — activado de serie, con un aviso único al usuario; desactivarlo manda sobre lo de serie; en Microsoft 365 Copilot, a petición.
- `AIOS/skills/nivel-adopcion/references/formatos.md` — `estado.md` con `activo: sí | no`, `activado` y `avisado`.
- `AIOS/systems/learning-system.md` — el paso de nivel-adopcion corre salvo `activo: no`.
- `AIOS/mapa-contenido.md` — la entrada de `episodic/adopcion/` y su excepción en las reglas de escritura.
- `AIOS/mapa-skills.md` — la entrada de `nivel-adopcion`.

### Repo (no se aplica a tu carpeta)

- README — el seguimiento de adopción, activado de serie, en «El día a día» y en «Qué hay en la carpeta».
- Tests — originales 2.9.1 de la migración y su comprobación; el seguimiento ya no es opcional de entrada; casos de comportamiento nuevos.

## [2.9.1] - 2026-12-01

En Microsoft 365 Copilot, «Editar instrucciones» ya no está en el menú «…» de dentro del proyecto: Microsoft lo movió al «…» del proyecto en la barra lateral. La guía y el README dicen dónde está ahora. En las demás apps no cambia nada. Cómo actualizar, en `migrations/2.9.1.md`.

### Cambiado

- `AIOS/microsoft-copilot.md` — en «Preparación», dónde se crea el proyecto y dónde se editan sus instrucciones.

### Repo (no se aplica a tu carpeta)

- README — el mismo cambio en la instalación en Microsoft 365 Copilot.
- Tests — original 2.9.0 de la migración y su comprobación.

## [2.9.0] - 2026-12-01

El coach funciona en beta en Microsoft 365 Copilot, con Copilot Cowork, para quien trabaja en una empresa que solo permite Microsoft. Tu memoria vive en una carpeta de tu OneDrive, con los mismos archivos Markdown que en las demás apps, y el arranque en las instrucciones de un proyecto de Cowork. La revisión diaria es una automatización de Cowork que corre en la nube de Microsoft y solo escribe el log del día: lo que proponga para tus pendientes te lo enseña el coach en la siguiente tarea. Copilot no puede descargar nada de GitHub: el coach entra como un ZIP que adjuntas o que te llega por correo. Como Cowork no relee las tareas anteriores, el coach apunta lo importante en un registro de sesiones mientras trabajas, y cada vez que guarda algo Copilot te pide aprobación. Si ya usas el coach en otra app, no cambia nada: solo recibes la guía nueva. Cómo actualizar, en `migrations/2.9.0.md`.

### Añadido

- `AIOS/microsoft-copilot.md` — guía de Microsoft 365 Copilot: la carpeta de OneDrive, cómo se escribe (archivo entero, leído justo antes), las aprobaciones, la preparación del proyecto, la instalación desde el ZIP, el registro de sesiones, la revisión diaria como automatización que escribe solo el log del día (con «Permitir siempre cargar archivos nuevos» en su primera ejecución y los cambios de Pendientes en el log, para que el coach los pase a `ME.md` contigo), la actualización, la verificación y los límites.

### Cambiado

- `AIOS/entornos-locales.md` — Microsoft 365 Copilot en el alcance, con su fuente de conversaciones (el registro de sesiones) y su programación.
- `AIOS/mapa-contenido.md` — entrada de la guía nueva; el registro de sesiones (`episodic/sesiones/`) y su excepción en las reglas de escritura, también para Copilot.

### Repo (no se aplica a tu carpeta)

- README — instalación en Microsoft 365 Copilot, con su prompt, y la actualización desde un ZIP.
- INSTALL — paso 3, memoria propia de la app y prueba para Microsoft 365 Copilot.
- UPDATE — en Copilot, el repositorio es el ZIP de la versión nueva y cada archivo se escribe entero.
- Tests — originales 2.8.0 de la migración y su comprobación; casos de comportamiento de Copilot.

## [2.8.0] - 2026-11-30

Seguimiento de adopción, en beta y opcional. Si lo activas («activa el seguimiento de adopción»), la revisión diaria deja una nota de cómo trabajas con la IA: una ficha por día con lo que se observa en tus conversaciones con el coach y, cada pocas fichas, una revisión de tu etapa (Curiosidad, Exploración, Experimentación o Integración) leída por lo que haces, no por cuánto lo usas. No te pregunta nada ni añade propuestas. La nota vive en tu carpeta y solo sale si tú la envías: «prepara el informe de adopción» compone uno para tu entrenador, sin nada de lo que hablas. Está pensado para quien entrena con entaina. Al actualizar no se activa. Cómo actualizar, en `migrations/2.8.0.md`.

### Añadido

- `AIOS/skills/nivel-adopcion/SKILL.md` — la skill: activar y desactivar, ficha diaria, revisión de etapa, enseñar la nota e informe para enviar.
- `AIOS/skills/nivel-adopcion/references/rubrica.md` — las cuatro etapas, las siete dimensiones observables, la evidencia mínima por etapa, las reglas de lectura, qué bloquea y el estado de actividad.
- `AIOS/skills/nivel-adopcion/references/formatos.md` — formatos de `episodic/adopcion/`: estado, ficha, revisión e informe.

### Cambiado

- `AIOS/systems/learning-system.md` — la skill en el sistema y un paso nuevo en la secuencia: con el seguimiento activo, la ficha y la revisión, sin propuestas.
- `AIOS/mapa-skills.md` — entrada de `nivel-adopcion` en el Learning System.
- `AIOS/mapa-contenido.md` — entrada de `episodic/adopcion/`, su excepción en las reglas de escritura y sus formatos en la tabla de plantillas.

### Repo (no se aplica a tu carpeta)

- README — el seguimiento de adopción en «El día a día» y en «Qué hay en la carpeta».
- Tests — originales 2.7.1 de la migración y su comprobación; casos de comportamiento del seguimiento.

## [2.7.1] - 2026-11-30

En ChatGPT Work en la nube, el coach se ofrece a cerrar la conversación cuando parece terminada y, si aceptas, repasa lo apuntado y completa lo que faltó. Cerrar no es obligatorio: lo importante se apunta en el momento, así que una conversación que se queda abierta no se pierde. Y si un día quedó sin registro, en la siguiente conversación te pregunta una vez si hubo algo que guardar. En local no cambia el funcionamiento. Cómo actualizar, en `migrations/2.7.1.md`.

### Cambiado

- `AIOS/chatgpt-work-web.md` — instrucciones del proyecto con el ofrecimiento de cierre; en el registro de sesiones, el cierre opcional; en las conversaciones del día, qué hacer con un día sin registro; y lo que queda sin contrastar.

### Repo (no se aplica a tu carpeta)

- Tests — originales 2.7.0 de la migración y su comprobación; casos de comportamiento del cierre y del día sin registro.

## [2.7.0] - 2026-11-30

El coach funciona en beta en ChatGPT Work en la nube, desde el navegador o el móvil y sin carpeta en tu ordenador. Tu memoria vive en las Páginas de un Espacio de ChatGPT, una por archivo, y el arranque en las instrucciones de un proyecto. La revisión diaria es una tarea programada que corre en la nube. Como allí el coach no puede releer las conversaciones anteriores, apunta lo importante en un registro de sesiones mientras hablas. Si ya usas el coach en local, no cambia nada: solo recibes la guía nueva. Cómo actualizar, en `migrations/2.7.0.md`.

### Añadido

- `AIOS/chatgpt-work-web.md` — guía de ChatGPT Work en la nube: archivos como Páginas tituladas con su ruta, preparación del Espacio y del proyecto, instalación por Páginas, registro de sesiones, revisión diaria como tarea programada, verificación y límites.

### Cambiado

- `AIOS/entornos-locales.md` — ChatGPT Work en la nube en el alcance, con su fuente de conversaciones (el registro de sesiones) y su programación.
- `AIOS/mapa-contenido.md` — entrada de la guía nueva y, solo para la nube, el registro de sesiones (`episodic/sesiones/`) con su excepción en las reglas de escritura.

### Repo (no se aplica a tu carpeta)

- README — instalación en ChatGPT Work en la nube, con su prompt.
- INSTALL — paso 3 y prueba para ChatGPT Work en la nube.
- UPDATE — en la nube, la carpeta es el Espacio y cada archivo, una Página.
- Tests — originales 2.6.0 de la migración y su comprobación; casos de comportamiento de la beta.

## [2.6.0] - 2026-11-27

Lo que descartas en la revisión diaria tiene su sitio. Si el rechazo corrige un hecho, el coach lo guarda en positivo donde corresponde; si es una regla, en tu `ME.md`; y si solo rechazas la propuesta, en un registro propio que los learners consultan antes de proponer, para no repetirte lo mismo. Así `ME.md` deja de llenarse de «no proponer…». Al actualizar, el coach te enseña las notas de ese tipo que ya tengas en `ME.md` y, con tu OK, las lleva a su sitio. Cómo actualizar, en `migrations/2.6.0.md`.

### Añadido

- `AIOS/propuestas-descartadas.md` — registro de las propuestas rechazadas que no corrigen un hecho ni son una regla: una línea por rechazo, con destino, cambio, motivo y log de origen.

### Cambiado

- `AIOS/systems/learning-system.md` y `AIOS/systems/proyectos-y-areas.md` — consultan el registro antes de proponer y clasifican cada rechazo al resolver las propuestas: hecho corregido, regla o rechazo de la propuesta.
- `AIOS/skills/semantic-learner/SKILL.md`, `AIOS/skills/procedural-learner/SKILL.md` y `AIOS/skills/project-learner/SKILL.md` — paso de contraste con el registro.
- `AIOS/skills/contenido-janitor/SKILL.md` — vigila el formato del registro y reporta las notas de rechazo que queden en `ME.md`.
- `AIOS/mapa-contenido.md` — el registro en la navegación y su regla de escritura.

### Migrado

- Notas de rechazo de `ME.md` → a `knowledge/` si corrigen un hecho, al registro si solo recuerdan un rechazo; las reglas se quedan. Solo con tu OK, nota a nota.

### Repo (no se aplica a tu carpeta)

- Tests — originales 2.5.2 de la migración y su comprobación; caso de comportamiento del rechazo clasificado.

## [2.5.2] - 2026-11-23

El instalador recomienda apagar la memoria propia de la app (Claude o ChatGPT) y, en Claude Code, la memoria automática de la herramienta: el coach ya es tu memoria. Antes propone revisar lo que la app recuerda y traer al coach lo que valga. Es una recomendación; nada se apaga sin tu OK. Cómo actualizar, en `migrations/2.5.2.md`.

### Repo (no se aplica a tu carpeta)

- INSTALL — en el paso 3, recomendación de apagar la memoria de la app con los pasos de Claude y ChatGPT, oferta de desactivar la memoria automática de Claude Code en `.claude/settings.json` de la carpeta y aviso sobre la memoria local de Codex.
- README — el mismo paso recomendado, en una línea por app.

## [2.5.1] - 2026-11-20

Si empiezas a instalar el coach en el modo Work de ChatGPT, el instalador te propone pasarte a Codex, en la misma app de escritorio. Es donde hemos probado el recorrido completo. No cambia nada en tu carpeta. Cómo actualizar, en `migrations/2.5.1.md`.

### Repo (no se aplica a tu carpeta)

- INSTALL — en una instalación nueva en el modo Work, el coach recomienda en una frase pasar a Codex, explica cómo retomar allí la instalación sin perder lo hecho y continúa en Work si el usuario lo prefiere. Si no sabe en qué modo está, lo pregunta.
- README — recomienda Codex para quien trabaja con ChatGPT y avisa de que el instalador lo propondrá.

## [2.5.0] - 2026-11-05

En Cowork, la revisión diaria pasa a ser una sola tarea, como en las demás apps: primero Learning y después Proyectos y Áreas, sobre el mismo diario. Y la instalación pregunta siempre si crea la tarea de la revisión. Cómo actualizar, en `migrations/2.5.0.md`.

### Cambiado

- `AIOS/entornos-locales.md` — Cowork usa una revisión conjunta con su prompt, en lugar de dos tareas a las 23:30 y a las 23:45. Con dos tareas, la segunda podía arrancar mientras la primera seguía escribiendo el diario. Incluye cómo fundir las dos tareas de una instalación anterior, con el OK del usuario.
- `AIOS/systems/learning-system.md`, `AIOS/systems/proyectos-y-areas.md` y `AIOS/systems/pokm.md` — Cowork entra en la revisión conjunta junto a GPT local y Amazon Quick.

### Repo (no se aplica a tu carpeta)

- INSTALL — el paso de la revisión pregunta en todos los entornos si crea la tarea diaria y la crea con el OK del usuario; si dice que no, queda a demanda y se anota en Pendientes. En Claude Code ya no depende de que el instalador detecte la app de escritorio. Cowork configura una sola tarea.
- README — la revisión diaria es una sola tarea en Cowork, GPT local y Amazon Quick.
- Tests — originales 2.4.1 de la migración y su comprobación.

## [2.4.1] - 2026-10-30

El repositorio se llama ahora `Entaina/agente-personal`: el nombre anterior llevaba «claude» y «cowork», y el asistente funciona en más apps que esas. GitHub redirige la dirección antigua, así que nada se rompe. Cómo actualizar, en `migrations/2.4.1.md`.

### Cambiado

- `CLAUDE.md` y `AGENTS.md` — la dirección para retomar una instalación a medias apunta a `https://github.com/Entaina/agente-personal`.

### Repo (no se aplica a tu carpeta)

- README y UPDATE — los prompts de instalación y actualización usan la dirección nueva.

## [2.4.0] - 2026-10-29

El pOKM: un mapa opcional de los documentos de trabajo del usuario para que el coach los encuentre sin pedir rutas y sin abrir lo que no debe, que se pone al día solo en la revisión diaria. Y la revisión de Claude Code se programa con las tareas locales de la app de escritorio. Cómo actualizar, en `migrations/2.4.0.md`.

### Añadido

- `AIOS/skills/pokm/SKILL.md` y `AIOS/systems/pokm.md` — el usuario decide qué carpetas entran y con qué nivel: «índice» (se describen sus documentos), «mapa» (solo la carpeta) o «fuera». El mapa vive en `pokm/`, fuera de sus carpetas, con el formato de índices del OKM; nunca copia contenido ni cifras. Si la empresa ya tiene OKM, solo cubre lo que quede fuera de él. En Amazon Quick es beta: sin programa ni índices.
- `AIOS/integrations/pokm.py` — inventario por carpetas sin abrir archivos (abrir uno en Drive u OneDrive puede descargarlo), alcance con herencia, cambios desde la última foto con tope por pasada y límite de tiempo (lo no recorrido nunca cuenta como borrado), y texto de Word, Excel, PowerPoint y OpenDocument con la biblioteca estándar. Los documentos nativos de Google quedan como «solo en línea» con su enlace.

### Cambiado

- Revisión diaria — tercera fase tras Learning y Proyectos y Áreas: si el pOKM está activo, se pone al día sin propuestas, con cuatro límites (solo dentro del alcance elegido, lo sensible no se describe, tope de documentos por pasada y «Notas» del usuario intactas). Lo que cambió queda en la sección `## pOKM` del diario. Lo nuevo fuera del alcance se avisa y no entra.
- `AIOS/integrations/claude_code.py` — `/coach-review` incluye esa fase. La instalación concede tres permisos estrechos y gestionados: ejecutar `pokm.py` y el lector del historial (para que una revisión programada no se pare), leer las bases del pOKM activo y no leer lo marcado como fuera. Respeta las entradas del usuario y se detiene si retiró una gestionada.
- `AIOS/claude-code.md`, `AIOS/entornos-locales.md`, `AIOS/systems/learning-system.md` — la revisión de Claude Code se programa con una tarea programada local de la app de escritorio (corre con la app abierta y el equipo despierto, con recuperación al despertar), con su prompt. `/loop` no equivale a una tarea nocturna.
- `AIOS/amazon-quick.md` — apartado «pOKM (beta)»; la rutina admite que el pOKM escriba en su carpeta.
- Mapas y plantilla del diario — entrada `pokm/`, sección del pOKM en el mapa de skills y sección opcional `## pOKM` en el log.

### Repo (no se aplica a tu carpeta)

- README e INSTALL — el pOKM se menciona como opción al terminar la instalación, sin activarlo; la revisión de Claude Code se programa en la app de escritorio. UPDATE.md y la regla de oro añaden `pokm/` al contenido del usuario que nunca se toca.
- Pruebas — `tests/test_pokm.py` (alcance, herencia, cambios, carpetas sin decidir, tope, tiempo agotado, lectura de formatos y que nunca escribe en las carpetas del usuario) y permisos gestionados de la integración en `tests/test_claude_code.py`. Originales 2.3.2 de los archivos cambiados y su prueba de integridad.

## [2.3.2] - 2026-10-27

Corrección para Amazon Quick tras la prueba de instalación de 2.3.0 con un perfil de Ciudad de México. Cómo actualizar, en `migrations/2.3.2.md`.

### Cambiado

- `AIOS/amazon-quick.md` y `AIOS/entornos-locales.md` — la hora de una rutina de Quick se fija en la zona horaria de la cuenta (Settings → Appearance and language → Timezone), no en una propia. Si no coincide con la de `ME.md`, el usuario la cambia allí o la programación queda pendiente. La guía precisa además que la subida de la carpeta a la nube viene apagada al añadirla, que el creador de agentes puede meter el nombre de la cuenta en las instrucciones y que un cambio en el agente queda en borrador hasta publicarlo.

### Repo (no se aplica a tu carpeta)

- Migración 2.3.2 con los dos originales afectados de 2.3.1, prueba de su integridad y verificación del 27 de octubre en `tests/README.md`. `AIOS/VERSION.md` del repositorio pasa a 2.3.2.

## [2.3.1] - 2026-10-27

Claude Code en Windows sin Git ni pasos manuales con Python, y Cowork deja de ser la opción recomendada para instalaciones nuevas. Cómo actualizar, en `migrations/2.3.1.md`.

### Cambiado

- `AIOS/integrations/claude_code.py` — el hook `SessionStart` se registra sin shell: Claude Code lanza el Python que hizo la instalación por su ruta absoluta, con el adaptador como argumento. Deja de depender de `python3`, que en Windows suele faltar o abrir la Microsoft Store, y de las diferencias de comillas entre Git Bash y PowerShell. Reinstalar sustituye en su sitio el hook de texto de 2.2.0–2.3.0. Sin base de zonas horarias (Windows sin `tzdata`), el lector corta el día con la hora local del sistema e indica `timezone_source: system`.
- `AIOS/claude-code.md` — Python pasa a ser un paso de la instalación: el agente lo comprueba y, si falta, lo instala con el OK del usuario (`winget` para el usuario en Windows, herramientas de línea de comandos en macOS). Git no se instala y el aviso de Claude Code de que no está disponible se explica como normal. Ya no se pide `tzdata`. «Claude Code», sin «CLI».
- `AIOS/entornos-locales.md` — «Claude Code», sin «CLI»; el lector del historial remite a la ruta de Python si `python3` no responde.

### Repo (no se aplica a tu carpeta)

- README e INSTALL — Python lo instala el coach y Git no hace falta. Ahora mismo no se recomienda instalar en Cowork, que tiene problemas para leer las sesiones anteriores; las instalaciones existentes siguen igual. «Claude Code», sin «CLI».
- UPDATE.md — excepción a la edición quirúrgica: un archivo que coincide con el original adjunto se sustituye entero si la migración lo manda; los scripts de `AIOS/integrations/` nunca se editan por líneas.
- Migración 2.3.1 — el adaptador Python se sustituye entero si no se ha modificado, nunca por líneas; la reinstalación de Claude Code se hace una sola vez al final de la actualización.
- Pruebas — hook sin shell ejecutado como lo lanza Claude Code, sustitución del hook de 2.3.0, intérprete no identificable y lector sin base de zonas. Originales 2.3.0 de los dos archivos cambiados y su prueba de integridad.

Contrastado el 2026-10-27 en Linux con Claude Code 2.1.310: el hook sin shell registra la sesión y el lector recupera sus mensajes. Windows sigue sin probarse en una máquina real.

## [2.3.0] - 2026-10-27

Compatibilidad con la app de escritorio de Amazon Quick, sobre la misma carpeta local, y zona horaria del usuario en lugar de Madrid fija. Cowork, Claude Code y GPT conservan sus adaptadores. Cómo actualizar, en `migrations/2.3.0.md`.

### Añadido

- `AIOS/amazon-quick.md` — preparación de la carpeta en Quick, agente Coach que lee `AGENTS.md` al empezar cada conversación, lectura del historial de la cuenta, una revisión conjunta programada con el equipo encendido y la app abierta, verificación y límites conocidos.

### Cambiado

- Zona horaria del usuario — el coach fecha el día, las señales, el intervalo de conversaciones y los horarios con la línea «Zona horaria» de `ME.md` (identificador IANA). Sin esa línea, como en las instalaciones anteriores, sigue usando `Europe/Madrid`. Cambian `AIOS/entornos-locales.md` (la regla), `episodic-learner`, los sistemas de Learning y Proyectos y el mapa de contenido.
- `AIOS/claude-code.md` y `AIOS/integrations/claude_code.py` — el lector de historial toma la zona de `ME.md`, admite `--tz` e informa de la zona usada; `/coach-review` elige el día en esa zona. Sin la línea, mismo resultado que en 2.2.0.
- `AIOS/entornos-locales.md` — Quick en el alcance, el arranque, el historial y la programación. La versión web de Quick queda fuera, con el resto de modalidades cloud.
- Mapas y sistemas de Learning/Proyectos — Quick ejecuta las dos fases en una sola revisión, como GPT local, y su primera comprobación es una ejecución única a pocos minutos vista.
- Descripción de `episodic-learner` — incluye Quick; su workflow se conserva.

### Repo (no se aplica a tu carpeta)

- README e INSTALL — instalación en Quick con la ruta de la carpeta al principio del prompt, creación del agente Coach por el usuario y rutina dentro de la jornada. La entrevista confirma la zona horaria a partir de la ubicación y la plantilla `ME.md` gana la línea «Zona horaria»; solo afecta a instalaciones nuevas.
- Migración 2.3.0 con los ocho originales afectados de 2.2.0; no cambia los dos arranques ni los datos del usuario, `ME.md` incluido.
- Prueba de integridad de esos originales y prueba del lector con una zona distinta de Madrid; `AIOS/VERSION.md` del repositorio pasa a 2.3.0.

Contrastado el 2026-10-27 en macOS con Quick 1.1.3905 y una cuenta individual. La revisión conjunta completa, varias ejecuciones diarias, las cuentas de empresa con administrador y Windows siguen sin probar.

## [2.2.0] - 2026-10-07

Integración nativa de Claude Code CLI en la carpeta local del coach. Cowork y GPT conservan sus adaptadores. Cómo actualizar, en `migrations/2.2.0.md`.

### Añadido

- `AIOS/claude-code.md` — configuración, historial, revisión y verificación de Code; requiere Python 3.9+ y zona horaria Europe/Madrid.
- `AIOS/integrations/claude_code.py` — instalación local con vista previa, wrappers delgados de skills, `/coach-review` y hook SessionStart que registra solo metadatos de esta carpeta. Lector acotado a las transcripciones registradas, con fechas/fuentes, límites de lectura y cobertura parcial. No escanea historiales globales ni cambia permisos o programaciones.

### Cambiado

- `AIOS/entornos-locales.md`, mapas y sistemas de Learning/Proyectos — incorporan Code y la revisión conjunta a demanda. La programación del CLI depende de una sesión activa; no se presenta como tarea nocturna permanente.
- Descripción de `episodic-learner` — incluye Code; su workflow se conserva.
- `skill-installer` — reutiliza el alcance que ya haya elegido el usuario, concreta la ubicación nativa de Code y detiene la actualización ante wrappers personalizados.

### Repo (no se aplica a tu carpeta)

- README e INSTALL — añaden la instalación de Code en la carpeta permanente y su prueba en una sesión nueva. Las skills/hook se generan al activar esta integración, no se copian ya activados a otras apps.
- Migración 2.2.0 con los siete originales afectados de 2.1.0; no cambia los dos arranques ni los datos del usuario.
- Pruebas del adaptador y originales; `AIOS/VERSION.md` del repositorio pasa a 2.2.0.

El historial JSONL de Claude es un formato interno: cambios o fuentes inaccesibles se comunican como límites, nunca como falta de actividad. Las sesiones anteriores al alta no se importan automáticamente. Antigravity y cloud siguen fuera.

## [2.1.0] - 2026-09-22

Entrevista breve y soporte para ChatGPT Work / Codex en la app local, conservando Cowork. El acceso al historial se adapta a las herramientas realmente disponibles y declara la cobertura. Cómo aplicarlo, en `migrations/2.1.0.md`.

### Añadido

- `AGENTS.md` — las mismas instrucciones completas que `CLAUDE.md`, para que cada app use el archivo que reconoce. Ambos se mantienen sincronizados.
- `AIOS/entornos-locales.md` — acceso nativo a conversaciones de Cowork y GPT local, filtrado por proyecto/fecha, cobertura y programación. En GPT, una revisión conjunta; en Cowork, se conservan las dos tareas.

### Cambiado

- `CLAUDE.md` — conserva el arranque completo y coincide con `AGENTS.md`; se actualizan ambos en conjunto. La actualización preserva las reglas personalizadas y resuelve las diferencias antes de escribir.

- `AIOS/mapa-contenido.md` y `AIOS/mapa-skills.md` — registran el arranque común y el acceso a conversaciones de GPT. El mapa de contenido aclara cómo completar un día histórico a petición explícita sin perder su contenido ni propuestas.
- `AIOS/skills/episodic-learner/SKILL.md` — usa el adaptador local disponible, indica cobertura, no interpreta falta de acceso como falta de actividad y conserva señales/propuestas al reejecutarse. Los compromisos requieren evidencia del usuario.
- Las descripciones de `semantic-learner` y `procedural-learner` reflejan el orden secuencial; se mantienen sus criterios de aprendizaje.
- `AIOS/systems/learning-system.md` — las pasadas escriben en secuencia, mantienen el mismo día/log al cruzar medianoche y respetan propuestas ya resueltas; distingue prueba manual y ejecución programada.
- `AIOS/systems/proyectos-y-areas.md` — admite objetivos sin definir y la revisión conjunta en GPT; conserva la fecha del log y evita regenerar propuestas resueltas.

### Repo (no se aplica a tu carpeta)

- `INSTALL.md`, `README.md` y plantilla `ME.md` — tres bloques de entrevista, asistente personal y Goals opcionales. Los huecos de contexto detectados (rol, tareas frecuentes…) quedan en Pendientes para próximas sesiones, sin alargar la entrevista ni convertirlos en compromisos. Reanudación sin volver a copiar y prueba válida con cero propuestas.
- `migrations/2.1.0.md` y sus originales 2.0.0 — actualización conservadora y retomable; no cambia ME.md ni configura tareas automáticamente. Advierte del prompt antiguo de Cowork y ofrece adaptarlo con confirmación.
- `tests/` — comprobaciones del paquete y guía de pruebas de comportamiento; se excluye de la copia al usuario.
- `AIOS/VERSION.md` del repositorio pasa a `2.1.0`. Las releases de GitHub se gestionan aparte.

Antigravity, las modalidades web/cloud y la adaptación del historial de Claude Code CLI no se incorporan en esta versión.

## [2.0.0] - 2026-07-23

Las skills adoptan el estándar [Agent Skills](https://agentskills.io/specification): cada una pasa de archivo suelto a directorio con su `SKILL.md`, y su frontmatter al formato de la especificación — `name`, `description` (con las frases de disparo dentro) y `metadata` (`system`, `status`, fechas). Cambia la forma, no el contenido — con una excepción declarada: las tres skills que gestionan skills actualizan además su workflow. Es un salto MAYOR porque rompe las rutas canónicas y el esquema anterior. Cómo aplicarlo, en `migrations/2.0.0.md`.

### Migrado

- Las 11 skills del coach (contenido-janitor, episodic-learner, procedural-learner, project-janitor, project-learner, project-manager, pulidor, semantic-learner, skill-builder, skill-installer, skills-janitor) — de `AIOS/skills/<name>.md` a `AIOS/skills/<name>/SKILL.md`. En las ocho primeras solo cambian ruta y frontmatter (y en project-manager, una línea corregida: la detección diaria es de project-learner, no de semantic-learner); en skill-builder, skills-janitor y skill-installer también el workflow, puesto al día con el formato nuevo.
- Las skills creadas por el usuario — se transforman al formato nuevo en su carpeta, conservando el contenido íntegro.
- `AIOS/Templates/skill-template.md` — sustituida por la plantilla del formato nuevo (si la editaste, se te enseña la diferencia y eliges, como con las skills).

### Cambiado

- `AIOS/systems/skills.md` — nueva sección **El formato** (el contrato del estándar y su URL); skills-janitor pasa a auditar contra ella; los ejemplos, al formato nuevo.
- `AIOS/systems/pulidor.md`, `AIOS/systems/learning-system.md` y `AIOS/Templates/system-template.md` — retoques de una línea (las frases de disparo viven en la description; "archivo o directorio nuevo"; vocabulario).
- `AIOS/mapa-contenido.md` y `AIOS/mapa-skills.md` — la estructura de `skills/`, el destino de la plantilla y los estados apuntan al formato nuevo.

### Retirado

- Copias locales obsoletas de archivos del repositorio en la raíz de tu carpeta, solo si existen: `CHANGELOG.md`, `UPDATE.md`, `INSTALL.md`, `README.md`. No forman parte de la instalación — se leen siempre del repositorio.

> Al completar la migración hay que regenerar los wrappers que skill-installer hubiera instalado en tus agentes (apuntan a las rutas viejas); la migración lo recuerda al final.

### Repo (no se aplica a tu carpeta)

- `migrations/` — nuevo. Un archivo de instrucciones por versión (`migrations/1.1.0.md`, `migrations/2.0.0.md`), que `UPDATE.md` ejecuta en orden al actualizar, más su material de apoyo (`migrations/2.0.0/originals/`: los originales 1.1.0 de las 11 skills y de la plantilla, para detectar por comparación exacta si editaste algo). El CHANGELOG cuenta qué cambió; la migración, cómo aplicarlo.
- `UPDATE.md` — pasa a ser el ejecutor de migraciones: aplica `migrations/<versión>.md` por cada versión pendiente y define el vocabulario de operaciones (con la nueva **Migrado** y la regla de rutas movidas).
- `CHANGELOG.md` — el preámbulo remite a las migraciones; la regla de oro aclara que migrar no es borrar.
- `README.md` — el prompt de instalación excluye también `migrations/` de la copia; el de actualización pide aplicar también las migraciones que declare el CHANGELOG (antes prometía "de forma aditiva"); la descripción de `AIOS/` menciona el directorio por skill.
- `AIOS/VERSION.md` del repositorio pasa a `2.0.0` (el de tu carpeta lo fija el propio proceso de actualización al completar).

## [1.1.0] - 2026-07-16

Se incorpora `skill-installer` y se estrena el sistema de actualización (este `CHANGELOG.md`, `UPDATE.md` y el marcador `AIOS/VERSION.md`). Cómo aplicarlo, en `migrations/1.1.0.md`.

### Añadido

- `AIOS/skills/skill-installer.md` — nueva skill. Proyecta una skill canónica de `AIOS/skills/` al agente anfitrión (Cowork, Claude Code…) como skill nativa que el host descubre y dispara solo, con un wrapper delgado que apunta al canónico. No duplica el workflow ni usa symlinks. Cópiala tal cual desde el repositorio. *(Nota de la 2.0.0: esta ruta ya no existe en el repositorio — la skill vive ahora en `AIOS/skills/skill-installer/SKILL.md`. Si vienes de 1.0.0, salta esta copia: la migración de la 2.0.0 la crea directamente en su forma nueva.)*

> `AIOS/VERSION.md` se estrena en esta versión como marcador de versión, pero **no** es un archivo que se copie al actualizar (ver la nota del marcador en el preámbulo): lo escribe el propio proceso de actualización con la versión que va aplicando. En esta actualización, quedará en `1.1.0` al completarla.

### Cambiado

- `AIOS/systems/skills.md` — registrar `skill-installer`: (1) añadir `skill-installer` al final de la lista `skills:` del frontmatter; (2) añadir su bullet en la sección **Skills**; (3) añadir su línea en **Orquestación**; (4) el resumen del sistema ahora menciona que las skills "se proyectan nativas al agente anfitrión". Edición aditiva — conserva el resto de skills que tengas registradas.
- `AIOS/mapa-skills.md` — añadir la entrada de `skill-installer` bajo la sección **Skills — las capacidades del coach, gestionadas**, tras `skills-janitor`. Edición aditiva.
- `AIOS/mapa-contenido.md` — en la línea de `AIOS/` de la sección **Navegación**, mencionar `VERSION.md` como la versión instalada del coach. Edición aditiva.

### Repo (no se aplica a tu carpeta)

- `UPDATE.md` — nuevo. Prompt de actualización que un agente ejecuta desde el repositorio, análogo a `INSTALL.md`.
- `CHANGELOG.md` — nuevo (este archivo).
- `README.md` — nueva sección **Actualización** con su prompt para copiar y pegar; el prompt de **Instalación** ahora excluye también `UPDATE.md` y `CHANGELOG.md` de la copia.

## [1.0.0] - 2026-07-16

Primera versión con seguimiento del coach: arranque (`CLAUDE.md`, `ME.md`), mapas (`AIOS/mapa-contenido.md`, `AIOS/mapa-skills.md`), plantillas, sistemas y skills de Learning, Skills, Contenido, Proyectos y Áreas, y Pulidor, más el flujo de instalación (`README.md`, `INSTALL.md`).

Toda instalación anterior a `1.1.0` — es decir, sin `AIOS/VERSION.md` — se considera `1.0.0` a efectos de actualización.
