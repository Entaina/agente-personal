# Tu asistente personal en Cowork, Claude Code, GPT local, Amazon Quick, ChatGPT Work en la nube, Claude en la nube o Microsoft 365 Copilot

Un asistente cuya memoria vive en archivos Markdown: el agente es reemplazable; tu contexto es tuyo.

Compatible con Claude Cowork, Claude Code, ChatGPT Work / Codex en la app de escritorio y la app de escritorio de Amazon Quick, trabajando sobre una carpeta local. El acceso al historial y la automatización dependen de las herramientas que exponga tu app; el instalador comprueba esas capacidades. **En beta**, ChatGPT Work en la nube (web y móvil), con la memoria en las Páginas de un Espacio de ChatGPT: ver [más abajo](#chatgpt-work-en-la-nube-beta). También **en beta**, Claude en la nube (Cowork en claude.ai, la app o el móvil, o Claude Code en la nube), con la memoria en un documento de Claude Docs: ver [más abajo](#claude-en-la-nube-beta). Y **en beta**, Microsoft 365 Copilot (Copilot Cowork), con la memoria en una carpeta de OneDrive, para quien solo puede usar Microsoft en su empresa: ver [más abajo](#microsoft-365-copilot-beta). Antigravity y el resto de modalidades web/cloud, incluida la versión web de Quick, quedan pendientes.

**Ahora mismo no recomendamos instalarlo en Claude Cowork con una carpeta local**: tiene problemas para leer las sesiones anteriores, que es de donde aprende la revisión diaria. Si trabajas con Claude en tu ordenador, usa Claude Code; si quieres usarlo desde el navegador o el móvil, la beta de Claude en la nube. Las instalaciones que ya tienes en Cowork siguen funcionando.

Si trabajas con ChatGPT, **instálalo en Codex** y no en el modo Work: es donde hemos probado el recorrido completo, incluidas la lectura de conversaciones anteriores y la revisión diaria programada. Si empiezas en Work, el instalador te propondrá pasarte a Codex; puedes seguir en Work si lo prefieres.

## Qué ofrece cada plataforma

✅ funciona y está probado · ⚠️ con limitaciones o sin probar del todo · ❌ no disponible

| Plataforma | Estado | Arranca solo | Aprende de tus conversaciones | Revisión diaria sin el ordenador | Desde el móvil | Memoria en archivos Markdown | Mapa de tus documentos (pOKM) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Claude Code** (en tu ordenador) | ✅ Recomendado | ✅ | ✅ Las sesiones de la carpeta | ❌ App abierta y equipo despierto | ✅ Con el ordenador encendido (Remote Control) | ✅ | ✅ |
| **Codex** (app de escritorio de ChatGPT) | ✅ Recomendado | ✅ | ✅ | ❌ App abierta y equipo despierto | ✅ Con el ordenador encendido | ✅ | ✅ |
| **ChatGPT Work** (app de escritorio, con carpeta) | ⚠️ Mejor Codex | ✅ | ⚠️ Sin probar a fondo | ❌ App abierta y equipo despierto | ⚠️ Sin probar | ✅ | ✅ |
| **Claude Cowork** (con carpeta en tu ordenador) | ⚠️ No recomendado | ✅ | ⚠️ Falla al leer sesiones anteriores | ❌ Necesita el equipo | ❌ | ✅ | ✅ |
| **Amazon Quick** (app de escritorio) | ⚠️ | ⚠️ Con el agente Coach como predeterminado | ⚠️ Parcial | ❌ Equipo encendido y app abierta | ❌ | ✅ | ⚠️ Beta |
| **ChatGPT Work en la nube** | 🧪 Beta | ✅ Instrucciones del proyecto | ⚠️ Solo lo que el coach apunta | ⚠️ Probada como ejecución única; falta una noche real | ⚠️ Sin probar | ⚠️ Páginas de un Espacio | ❌ |
| **Claude en la nube: Cowork** | 🧪 Beta | ✅ Instrucciones del proyecto | ⚠️ Lo que apunta, completado con los chats del proyecto | ✅ Varias noches probadas | ⚠️ Sin probar | ⚠️ Pestañas de Claude Docs | ❌ |
| **Claude en la nube: Claude Code** | 🧪 Beta | ⚠️ Hay que pegar el texto de arranque | ⚠️ Las sesiones del coach (parcial en la prueba) | ⚠️ Sin probar como tarea programada | ⚠️ Sin probar | ⚠️ Pestañas de Claude Docs | ❌ |
| **Microsoft 365 Copilot** (Copilot Cowork) | 🧪 Beta | ✅ Instrucciones del proyecto | ⚠️ Solo lo que el coach apunta | ✅ Una noche probada, tras aprobarla una vez | ⚠️ Sin probar | ✅ En OneDrive | ❌ |

- **Aprende de tus conversaciones**: la revisión diaria lee lo que hablasteis. Donde dice «lo que el coach apunta», lee el registro de sesiones que el coach escribe mientras habláis: lo importante queda, pero se le puede escapar algo.
- **Memoria en archivos Markdown**: tu memoria son archivos normales que puedes copiar o llevarte a otra app. Las Páginas de ChatGPT y las pestañas de Claude Docs guardan lo mismo, pero hay que exportarlas (en Claude en la nube, el coach te las da en un ZIP: ver [más abajo](#claude-en-la-nube-beta)).
- En Microsoft 365 Copilot, cada vez que el coach guarda algo, Copilot te pide aprobación, y sustituir un archivo que ya existe a veces no se guarda (el coach lo comprueba y lo dice).
- Si dudas: en tu ordenador, Claude Code o Codex; desde el móvil o sin ordenador, la beta de tu plataforma.

## Instalación

1. Crea una carpeta nueva y **vacía** en tu ordenador (por ejemplo, `mi-coach`). No la muevas ni la renombres después.
2. Abre Cowork o Codex (en la app de escritorio de ChatGPT) y selecciona esa carpeta. En Codex elige **trabajar localmente**, sin crear un worktree; el modo Work también funciona, pero recomendamos Codex. En Claude Code, abre una terminal en esa carpeta y ejecuta `claude`; la integración nativa usa Python 3.9 o posterior; si no lo tienes, el coach lo instala durante la instalación, con tu permiso. Git no hace falta: en Windows, Claude Code puede avisar de que no está disponible y funciona igual. En Amazon Quick, conecta la carpeta en Customize → Knowledge y abre un chat; al pegar el prompt del paso 3, añade al principio una línea con la ruta: «La carpeta de trabajo es «NOMBRE» (RUTA COMPLETA).». Revisa antes las opciones de indexación de esa carpeta: suben los archivos a la nube y el coach no las necesita.
3. Copia y pega este prompt en el chat:

```
Instala mi asistente personal en esta carpeta local permanente. Si estamos en Claude Code, configura su integración nativa con alcance local de proyecto, conservando cualquier configuración existente:

1. Copia toda la estructura del repositorio
   https://github.com/Entaina/agente-personal en esta carpeta.
   No clones el repositorio (nada de git clone): descarga y copia los
   archivos, nada más. Todos los archivos y carpetas, tal cual, sin
   reescribirlos, reordenarlos ni "mejorarlos" — excepto README.md,
   INSTALL.md, UPDATE.md, CHANGELOG.md, las carpetas migrations/ y tests/ y cualquier
   archivo de git (.git, .gitkeep, .gitignore...), que no se copian. Las carpetas vacías del
   repo (projects/, areas/, knowledge/, episodic/logs/) créalas vacías. Si
   la carpeta no está vacía, párate y avísame antes de tocar nada.
2. Verifica que la copia está completa comparándola con el árbol del
   repositorio, y enséñame el resultado en una línea.
3. Lee INSTALL.md en el repositorio (sin copiarlo) y ejecútalo: empieza
   la entrevista de instalación y sigue sus pasos hasta el final.
```

4. Responde tres bloques breves: quién eres (con tu ubicación, para fijar tu zona horaria), cómo llamar al asistente y cómo te gusta trabajar. Una pregunta cada vez; di «siguiente» si alguna no aplica. No necesitas definir objetivos.
5. Comprueba tu primer log y responde a las propuestas, si las hay. Si faltan herramientas para automatizar, el instalador te indicará qué queda pendiente. En Amazon Quick, crea además el agente Coach con el texto que te dé el instalador (Customize → Agents → Create → From chat) y márcalo como predeterminado (menú «⋮» del agente → Make default) para que cada chat nuevo empiece con él: Quick no lee las instrucciones de la carpeta por sí solo.

**Recomendado: apaga la memoria propia de la app.** Tu coach ya es tu memoria; si la app guarda otra por su cuenta, tu contexto queda repartido y una parte atada a esa app. Antes de apagarla, revisa qué recuerda y pásale al coach lo que valga. En Claude: Settings → Your Claude, «Manage» junto a «Your memory», y luego apaga «Generate memory from chats» («Reset memory» la borra; «Pause memory» la conserva sin usarla). En ChatGPT: Settings → Personalization → Memory, «Manage», y luego «Delete and turn off memory» (o apaga «Reference saved memories» y «Reference chat history»). En Claude Code y Codex hay además una memoria propia de la herramienta: el instalador te propondrá apagarla. En ChatGPT Work en la nube, de momento solo revísala: el proyecto del coach necesita la memoria predeterminada. En Claude en la nube, también solo revísala: apagarla no está probado allí. En Microsoft 365 Copilot, el coach no la usa: revisa lo que recuerda y trae lo que valga. En cuentas de empresa puede controlarlo tu administrador.

Si la entrevista se interrumpe, pide «retoma mi instalación leyendo INSTALL.md del repositorio». No vuelvas a copiar la estructura sobre la carpeta existente.

### ChatGPT Work en la nube (beta)

Para usar el coach desde el navegador o el móvil, sin carpeta en tu ordenador. Necesitas un plan de ChatGPT con Work. Tu memoria vive en las Páginas de un Espacio de ChatGPT, cada una con el nombre de un archivo del coach. Es una beta: el coach aprende de lo que apunta durante cada conversación, porque en la nube no puede releer las conversaciones anteriores. Si trabajas siempre en el ordenador, es mejor Codex con una carpeta local.

1. En ChatGPT, «Espacio» → «Crear» → «Espacio», con el nombre «Coach».
2. «Proyectos» → nuevo proyecto «Coach». Al crearlo, elige la memoria **Predeterminada** (con «Solo proyecto» no hay modo Work). En los ajustes del proyecto, deja «Acceso al espacio» habilitado y pega en las instrucciones el texto de la sección «Preparación» de [AIOS/chatgpt-work-web.md](AIOS/chatgpt-work-web.md). Si a tu Espacio le pusiste otro nombre, cambia «Coach» por ese nombre en el texto. No compartas el proyecto: si lo compartes, pierde el acceso al Espacio.
3. Abre un chat nuevo dentro del proyecto, en modo **Work**, y pega este prompt:

```
Instala mi asistente personal en ChatGPT Work en la nube (beta), en mi Espacio «Coach»:

1. Lee AIOS/chatgpt-work-web.md del repositorio
   https://github.com/Entaina/agente-personal y síguelo: cada archivo
   del repositorio es una Página de mi Espacio cuyo título es su ruta.
2. Copia toda la estructura como Páginas, con el contenido tal cual, sin
   reescribirlo — excepto README.md, INSTALL.md, UPDATE.md, CHANGELOG.md,
   las carpetas migrations/, tests/ y AIOS/integrations/ y cualquier
   archivo de git, que no se copian. Si el Espacio ya tiene Páginas del
   coach, crea solo las que falten y avísame.
3. Verifica que están todas comparándolas con el árbol del repositorio,
   y enséñame el resultado en una línea.
4. Lee INSTALL.md en el repositorio (sin copiarlo) y ejecútalo: empieza
   la entrevista de instalación y sigue sus pasos hasta el final.
```

La copia lleva unos minutos y puede necesitar que le digas «sigue». Si ChatGPT te pide permiso para usar tu navegador, deniégalo: no hace falta. El resto es igual: la entrevista, la revisión diaria (una tarea programada que corre en la nube, sin el ordenador encendido) y las propuestas. Desde el móvil, abre el proyecto «Coach» y trabaja en él.

### Claude en la nube (beta)

Para usar el coach desde claude.ai, la app de Claude o el móvil, sin carpeta en tu ordenador. Necesitas un plan de pago de Claude con Claude Docs activado (en Enterprise lo activa un propietario). Tu memoria vive en un documento de Claude Docs, con una pestaña por archivo del coach. Es una beta: en Cowork, la revisión diaria aprende de lo que el coach apunta durante cada conversación, porque la tarea programada no puede releerlas. Si trabajas siempre en el ordenador, es mejor Claude Code con una carpeta local.

1. En claude.ai, «Proyectos» → «Nuevo proyecto», con el nombre «Coach» y el «Coordinador del proyecto» desactivado. No añadas contexto.
2. Dentro del proyecto, abre una sesión nueva y pega este prompt:

```
Instala mi asistente personal en Claude en la nube (beta), con la memoria en
un documento de Claude Docs:

1. Lee AIOS/claude-nube.md del repositorio
   https://github.com/Entaina/agente-personal y síguelo: cada archivo
   del repositorio es una pestaña del documento «Coach» cuyo nombre es su
   ruta. Dame el enlace del documento en cuanto lo crees.
2. Copia toda la estructura como pestañas, con el contenido tal cual, sin
   reescribirlo — excepto README.md, INSTALL.md, UPDATE.md, CHANGELOG.md,
   las carpetas migrations/, tests/ y AIOS/integrations/ y cualquier
   archivo de git, que no se copian. Si ya tengo un documento del coach,
   te doy su enlace: crea solo las pestañas que falten.
3. Verifica que están todas comparándolas con el árbol del repositorio,
   y enséñame el resultado en una línea.
4. Lee INSTALL.md en el repositorio (sin copiarlo) y ejecútalo: empieza
   la entrevista de instalación y sigue sus pasos hasta el final.
```

Guarda el enlace del documento en cuanto te lo dé: Claude no busca documentos por nombre. La copia lleva unos 20 minutos y puede necesitar que le digas «sigue». Al final, el instalador te dará el texto para las instrucciones del proyecto (fila «Instrucciones» → «Añadir») y te enseñará el de la revisión diaria. Cuando le des el OK, crea él mismo la tarea programada en el proyecto: corre en la nube, sin el ordenador encendido. Después lánzala una vez con «Ejecutar ahora» desde su ficha, para comprobar que funciona. Desde el móvil, abre el proyecto «Coach» y trabaja en él.

También funciona en **Claude Code en la nube** (claude.ai/code o la pestaña Code de la app), en una sesión sin repositorio y con el mismo prompt. Allí la revisión puede leer tus conversaciones enteras, pero el texto de arranque hay que pegarlo al empezar cada sesión del coach.

**Llevarte tu coach en una carpeta.** El «Exportar» de Claude Docs saca todas las pestañas en un solo archivo. Para tener la carpeta, con un archivo por pestaña, pídeselo al coach en una conversación nueva del proyecto «Coach»:

```
Exporta mi coach como carpeta: lee todas las pestañas de mi documento
del coach y dame un archivo ZIP descargable con un archivo .md por
pestaña, en su ruta (la pestaña «AIOS/mapa-skills.md» va a
AIOS/mapa-skills.md). Si una pestaña empieza con un bloque de código
yaml, conviértelo en frontmatter entre líneas ---. Las pestañas que
solo agrupan otras no se exportan. Al final dime cuántos archivos
lleva el ZIP. No cambies nada del documento.
```

Tarda un par de minutos y no toca el documento. Sirve como copia de seguridad o para llevarte el coach a otra app.

### Microsoft 365 Copilot (beta)

Para usar el coach dentro del entorno de Microsoft de tu empresa, sin carpeta en tu ordenador y sin sacar nada de ese entorno. Necesitas la licencia de Microsoft 365 Copilot y acceso a Cowork, que te da tu departamento de informática. Tu memoria vive en una carpeta de tu OneDrive, con los mismos archivos que en las demás apps. Es una beta: el coach aprende de lo que apunta durante cada tarea, porque Copilot no puede releer las tareas anteriores, y cada vez que guarda algo Copilot te pide aprobación.

1. Descarga el coach en un ZIP: [agente-personal-main.zip](https://github.com/Entaina/agente-personal/archive/refs/heads/main.zip). Copilot no puede descargarlo por su cuenta. Si tu empresa bloquea GitHub, pídeselo por correo a tu entrenador.
2. En Copilot (copilot.cloud.microsoft o la app Microsoft 365 Copilot), en la barra lateral, pulsa el «+» que hay a la derecha de «Proyectos» y crea el proyecto con el nombre «Coach». Después, en la barra lateral, pasa el ratón por el proyecto, pulsa el «…» que aparece a su derecha y elige «Editar instrucciones», y pega el texto de la sección «Preparación» de [AIOS/microsoft-copilot.md](AIOS/microsoft-copilot.md) (está también dentro del ZIP). No añadas archivos en «Contexto del proyecto»: el coach lee su memoria de OneDrive.
3. Dentro del proyecto, abre una tarea nueva en modo **Cowork**, adjunta el ZIP («+» → «Cargar imágenes y archivos») o di en qué correo te llegó, y pega este prompt:

```
Instala mi asistente personal en Microsoft 365 Copilot (beta), en la carpeta
Documents/Coach de mi OneDrive:

1. El coach está en el ZIP adjunto (o en el correo que te indico).
   Descomprímelo, lee AIOS/microsoft-copilot.md de dentro y síguelo.
2. Copia toda la estructura a esa carpeta de OneDrive, con los archivos tal
   cual, sin reescribirlos — excepto README.md, INSTALL.md, UPDATE.md,
   CHANGELOG.md, las carpetas migrations/, tests/, AIOS/integrations/ y
   .claude/ y cualquier archivo de git, que no se copian. Si la carpeta ya
   tiene archivos del coach, crea solo los que falten y avísame.
3. Verifica que están todos comparándolos con el ZIP, y enséñame el
   resultado en una línea.
4. Lee INSTALL.md dentro del ZIP (sin copiarlo) y ejecútalo: empieza la
   entrevista de instalación y sigue sus pasos hasta el final.
```

Copilot te pedirá aprobación para crear carpetas y subir archivos: en el primer aviso de cada uno, elige «Permitir siempre» y no tendrás que aprobar los cuarenta archivos uno a uno. La copia lleva unos minutos. Al final, el instalador te dará el texto de la revisión diaria para crearla en «Automatizaciones» → «Agregar» → «Crear con Cowork»: en su primera ejecución elige «Permitir siempre cargar archivos nuevos», para que cada noche cree su log sin esperar tu aprobación. Si alguna mañana la ves esperando, apruébala con «Permitir siempre». La revisión no toca tu ficha: lo que proponga para tus pendientes te lo enseña el coach en la siguiente tarea. El resto es igual: la entrevista, la revisión diaria y las propuestas.

## El día a día

- Trabaja con tu coach con normalidad: prepara reuniones, piensa decisiones, pídele que pula tu trabajo ("pule esto", "¿qué se me escapa?").
- En Claude Code quedan disponibles las skills nativas y `/coach-review` para la revisión conjunta; el historial registrado se limita a esta carpeta desde que se activa la integración. Para programar la revisión, usa una tarea programada local de la app de escritorio de Claude (pestaña Code): corre en tu ordenador, en la carpeta del coach, con la app abierta y el equipo despierto.
- Si quieres que el coach encuentre tus documentos sin darle rutas, pídele «haz el mapa de mis documentos». Es el pOKM: decides qué carpetas entran, con qué detalle y qué queda fuera; tus archivos no se mueven y el mapa se pone al día solo en la revisión diaria. Es opcional, y en Amazon Quick está en prueba.
- El seguimiento de adopción (beta) viene activado: la revisión diaria deja en `episodic/adopcion/` una nota de cómo trabajas con la IA, sin preguntarte nada. La primera vez te lo dice, y si no la quieres basta con «desactiva el seguimiento de adopción». En Microsoft 365 Copilot sigue siendo a petición. La nota es tuya: pídele «cómo voy con la IA» para leerla y «prepara el informe de adopción» para enviársela a tu entrenador. No sale de tu carpeta si no la envías tú.
- La revisión diaria aprende de ti y detecta proyectos y avances. Cowork, GPT local y Amazon Quick ejecutan ambas fases en una sola tarea para que terminen en orden; en Claude Code es `/coach-review`, que también se puede programar. En Quick, esa tarea es una rutina que necesita el ordenador encendido y la app abierta a su hora: prográmala dentro de tu jornada. Configúrala solo en una app por carpeta y mantén el ordenador y la app abiertos.
- Para poner orden en lo que llevas, pídele «revisa mis áreas y proyectos y propónme cómo organizarlos». Te enseña una tabla con lo que hay, dónde iría y por qué (áreas, subáreas, proyectos, lo que pasa a carpeta) y solo mueve lo que apruebes. La revisión diaria también te propone un reajuste cuando ve que un área se ha desbordado o que hay proyectos sin sitio, como mucho uno por noche.
- Revisa las propuestas y contesta sí o no. Los cambios duraderos requieren tu permiso; el registro diario y los Pendientes se actualizan directamente. El log indica si solo se pudo consultar parte del historial. No disponer del historial no significa que no hayas trabajado.

## Actualización

Cuando el repositorio incorpore mejoras (nuevas skills, sistemas afinados), pon tu coach al día sin perder nada tuyo:

1. Abre tu carpeta del coach en la app local (la misma de siempre). En ChatGPT Work en la nube, abre un chat en modo Work dentro del proyecto «Coach»: la actualización trabaja sobre las Páginas del Espacio. En Claude en la nube, abre una sesión en el proyecto «Coach» (o una sesión del coach en Claude Code): la actualización trabaja sobre las pestañas del documento. En Microsoft 365 Copilot, abre una tarea en el proyecto «Coach» y adjunta el ZIP de la versión nueva (el mismo enlace de la instalación): Copilot no puede descargarlo.
2. Copia y pega este prompt en el chat:

```
Actualiza mi coach con los últimos cambios del repositorio, sin tocar nada mío:

1. Lee UPDATE.md del repositorio
   https://github.com/Entaina/agente-personal (sin copiarlo) y
   ejecútalo al pie de la letra.
2. Mira la versión instalada (AIOS/VERSION.md, o 1.0.0 si no existe) frente al
   CHANGELOG.md del repositorio, enséñame en lenguaje llano qué versiones nuevas
   hay y qué aportan, y espera mi OK antes de aplicar nada.
3. Aplica solo los cambios que me falten, incluidas las migraciones de formato
   que declare el CHANGELOG, siempre con mi OK. No toques ME.md, projects/,
   areas/, knowledge/, episodic/ ni pokm/, y no pierdas nada que yo haya creado. Al
   terminar, actualiza AIOS/VERSION.md y enséñame el resumen.
```

3. Revisa lo que te propone y confirma. Nada se aplica sin tu OK, y tu contenido (ME.md, proyectos, áreas, conocimiento, logs) nunca se toca.

## Qué hay en la carpeta

- `AGENTS.md` y `CLAUDE.md` — las mismas instrucciones completas de arranque, con ambos nombres para que cada app lea su archivo habitual. Se mantienen sincronizados.
- `AIOS/entornos-locales.md` — adaptación del historial y las tareas a cada app local.
- `AIOS/amazon-quick.md` — preparación de la carpeta, agente Coach, historial, rutina y límites en la app de escritorio de Amazon Quick.
- `AIOS/chatgpt-work-web.md` — el coach en ChatGPT Work en la nube (beta): Páginas, instrucciones del proyecto, registro de sesiones y revisión programada.
- `AIOS/claude-nube.md` — el coach en Claude en la nube (beta): documento de Claude Docs, instrucciones del proyecto, registro de sesiones y revisión programada.
- `AIOS/microsoft-copilot.md` — el coach en Microsoft 365 Copilot (beta): carpeta de OneDrive, instrucciones del proyecto de Cowork, instalación desde un ZIP, registro de sesiones y revisión como automatización.
- `AIOS/claude-code.md` — instalación de skills, registro de sesiones y revisión en Claude Code. Su adaptador local está en `AIOS/integrations/claude_code.py`; se ejecuta solo al activar Code.
- `ME.md` — quién eres y cómo trabajar contigo. Lo rellena la entrevista; es tuyo.
- `projects/` — tus proyectos: cosas con final, con estado (pending, working, done). Cada uno es un archivo hasta que tiene material propio; entonces pasa a carpeta, con su ficha en `README.md`.
- `areas/` — tus áreas de responsabilidad: lo que no se acaba y hay que mantener bien. Un área puede tener subáreas, de un solo nivel.
- `knowledge/` — tu mundo: clientes, personas, equipo. Nace vacía y crece con tu firma.
- `pokm/` — el mapa de tus documentos, si lo activas. No existe hasta entonces; dice dónde está cada cosa, sin copiarla.
- `episodic/logs/` — un log por día, escrito por el coach.
- `episodic/adopcion/` — el seguimiento de adopción (beta). Aparece tras la primera revisión diaria, salvo que lo desactives.
- `AIOS/` — mapas, plantillas, skills (un directorio por skill) y sistemas del coach. Crece vía skill-builder, también con tu firma.
