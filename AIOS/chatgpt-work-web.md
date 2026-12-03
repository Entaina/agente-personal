# ChatGPT Work en la nube (beta)

Adaptación del coach a ChatGPT Work en la web, el móvil o la app de escritorio sin carpeta local. No hay carpeta: la memoria vive en las **Páginas de un Espacio** de ChatGPT, el arranque en las **instrucciones de un Proyecto** y la revisión diaria en una **tarea programada**. Los canónicos siguen siendo los mismos archivos del repositorio, copiados como Páginas. Contrastada el 2026-11-30 en un workspace Business con perfiles ficticios. Las pantallas y las herramientas cambian a menudo y la ayuda de OpenAI va por detrás: comprueba la herramienta real antes de llamarla y no des por imposible algo que no has probado.

Es una versión **beta**: funciona sin carpeta local y desde el móvil, pero aprende de lo que el coach apunta durante cada conversación, no de leer las conversaciones enteras. Si el usuario tiene la app de escritorio y no necesita el móvil, recomiéndale Codex con carpeta local (ver `AIOS/entornos-locales.md`).

## Cómo trabaja

- **Archivos = Páginas.** Cada archivo del coach es una Página del Espacio cuyo título es su ruta relativa: «ME.md», «AIOS/mapa-contenido.md», «episodic/logs/2026-11-30.md». Donde cualquier documento del coach diga «archivo», «carpeta», «crear» o «listar el árbol», entiende Páginas con ese título o con ese prefijo. Una carpeta vacía es solo un prefijo sin Páginas todavía. El agente no puede crear carpetas en el Espacio y, aunque sí puede anidar Páginas, el coach no las anida: el título con la ruta basta para encontrar cada archivo. No simules carpetas con Páginas vacías.
- **Herramienta.** Work lee, crea y edita Páginas con la herramienta de Espacios («ChatGPT Space»; en la versión contrastada, `edit_page` para editar). Las ediciones se guardan solas. Una Página se edita de forma quirúrgica: cambia solo lo pedido y vuelve a leerla para comprobarlo.
- **Formato.** Las Páginas convierten el Markdown: encabezados, listas, negritas, código en línea y tablas se conservan, pero no los espacios ni los saltos de línea exactos (en la prueba cambiaron en 33 de 36 Páginas). Al comparar una Página con un archivo del repositorio o con un original de una migración, compara el contenido e ignora esas diferencias; no la des por personalizada solo por ellas. El frontmatter YAML puede verse como texto o como bloque de código: consérvalo y léelo igual.
- **Arranque.** ChatGPT no lee `AGENTS.md` por su cuenta. Lo hacen las instrucciones del Proyecto del coach, que mandan leer las Páginas de arranque al empezar cada conversación (texto abajo).
- **Requisitos del Proyecto.** Memoria «Predeterminada» y «Acceso al espacio» habilitado, en un Proyecto privado. Con memoria «Solo proyecto» no hay modo Work ni acceso al Espacio, y si se comparte el Proyecto, se desactiva el acceso al Espacio. El tipo de memoria se elige al crear el Proyecto y no se puede cambiar: si se eligió mal, crea un Proyecto nuevo.
- **Historial.** Work no puede abrir las conversaciones anteriores: solo recibe extractos de la memoria de ChatGPT, sin garantía de cobertura (en la prueba acertó una decisión de dos). Por eso el coach apunta lo importante en el momento, en el registro de sesiones, y la revisión diaria parte de ese registro.

## Preparación (la hace el usuario, dos minutos)

1. En la barra lateral, «Espacio» → «Crear» → «Espacio». Nombre: «Coach». Si eliges otro nombre, cámbialo también en el texto de abajo.
2. «Proyectos» → nuevo proyecto «Coach», con memoria **Predeterminada**. En sus ajustes, comprueba que «Acceso al espacio» está habilitado y pega en las instrucciones este texto, con el nombre real del Espacio:

> Eres mi coach personal. Tu memoria vive en mi Espacio «Coach» de ChatGPT: cada archivo es una Página cuyo título es su ruta (por ejemplo, «ME.md» o «AIOS/mapa-contenido.md»). Al empezar cada conversación, antes de responder, lee con la herramienta de Espacios las Páginas «AGENTS.md», «ME.md», «AIOS/mapa-contenido.md», «AIOS/mapa-skills.md» y «AIOS/chatgpt-work-web.md» y sigue lo que dicen; donde hablen de archivos y carpetas, aplica esa última, que adapta todo a las Páginas. Si aún no existen, estamos instalando: sigue el encargo del usuario. Cuando en esta conversación haya una decisión, un pendiente nuevo o resuelto, algo que contradiga lo que sabes o una preferencia, apúntalo en ese momento en la Página del día «episodic/sesiones/AAAA-MM-DD.md», como indica esa guía, sin pedir permiso y sin anunciarlo. Cuando la conversación parezca terminada, ofrécete una vez, en una línea, a cerrarla; si acepto o te pido «cierra la sesión», repasa la conversación y completa esa entrada. Fuera del Espacio, no escribas nada sin que te lo pida.

3. En el Proyecto, chat nuevo en modo **Work** y el prompt de instalación del README.

## Instalación

- Lee el repositorio con las herramientas web de Work (la API de GitHub o los archivos `raw` sirven) y crea una Página por archivo, con el título igual a su ruta y el contenido copiado tal cual. Se excluyen los mismos archivos que en la instalación local y, además, `AIOS/integrations/` (programas que solo corren con una carpeta local).
- Son unas 36 Páginas: en la prueba bastó un turno de unos cuatro minutos, pero puede llevar varios. Antes de crear, lista las Páginas del Espacio y crea solo las que falten; así una instalación interrumpida se retoma sin duplicar. Al terminar, compara la lista de Páginas con el árbol del repositorio y enséñaselo al usuario en una línea.
- Si ChatGPT pide permiso para usar el navegador del usuario («Allow ChatGPT to use your Chrome?» o equivalente), recomienda **Denegar**: la instalación no lo necesita.
- Sigue después `INSTALL.md`: la entrevista y `ME.md` igual que en local, escribiendo en la Página «ME.md». El nombre de la cuenta de ChatGPT no es el del usuario: pregúntalo como cualquier otro dato, una pregunta por turno. Sobre la memoria propia de ChatGPT, en la nube de momento no recomiendes apagarla: el Proyecto necesita la memoria Predeterminada y no está probado que Work y el acceso al Espacio sigan igual sin ella. Propón solo revisar lo que recuerda y traer al coach, con su OK, lo que valga.
- Para listar o comprobar tareas programadas, usa la herramienta de tareas o pide al usuario que mire «Tareas programadas»; no uses su navegador.

## Registro de sesiones

Una Página por día, «episodic/sesiones/AAAA-MM-DD.md», en la zona horaria de `ME.md`. Créala la primera vez que haga falta, con ese título exacto (la ruta), que es por el que la busca la revisión; si quieres, su primera línea puede ser «# Sesiones AAAA-MM-DD». Las Páginas del registro se conservan después de consolidar el log: son historia, como los logs. Cada conversación tiene su apartado, con la hora de inicio y el tema, y una línea por señal, con los tipos del log:

```
## 10:42 — Preparar la reunión con el proveedor
- decidido: pedir dos presupuestos antes del viernes.
- no resuelto: quién valida el contrato.
- preferencia/regla (propuesta): los resúmenes en una página.
- novedoso: el proveedor cambia de interlocutor.
```

- Se apunta en el momento, no al final: la conversación puede quedarse abierta. Una línea por señal; lo trivial no se apunta.
- **Cierre, opcional.** El registro no depende de cerrar: lo importante ya está apuntado. Cerrar es un repaso. Cuando la conversación parezca terminada (el usuario da las gracias, se despide o da el tema por cerrado), ofrécelo una sola vez, en una línea: «¿La cierro y repaso lo apuntado?». Si acepta o pide «cierra la sesión», relee la conversación, añade al apartado lo que faltó y corrige lo mal apuntado, y dile en una línea cuántas señales hay. Si no contesta o sigue con otra cosa, no insistas. Nunca condiciones nada a que cierre.
- Usa las palabras del usuario. Una preferencia que solo deduces va marcada «(propuesta)»; si el usuario la confirma, «(confirmada)». Lo que propone el asistente no es una decisión del usuario.
- Este registro no sustituye a la confirmación: lo que cambie `ME.md`, `knowledge/`, `projects/` o `areas/` sigue necesitando su OK, en la conversación o en la revisión.
- No apuntes contenido de otras personas que el usuario no quiera guardar. Si pide no registrar una conversación, no lo hagas.

## Conversaciones del día

La fuente de la revisión diaria es la Página «episodic/sesiones/AAAA-MM-DD.md» del día, más la conversación en curso. Los extractos de la memoria de ChatGPT («Contexto personal» u otra herramienta equivalente) no son una lectura de las conversaciones: como mucho sirven para preguntar al usuario, nunca como evidencia de una decisión. La cobertura es **Parcial: registro de sesiones** salvo que puedas acreditar más. Si el registro del día no existe, el log dice «No disponible: sin registro de sesiones», que no equivale a un día sin actividad.

**Día sin registro.** La revisión no avisa por eso: un día sin conversaciones también lo deja así. Lo recoge el coach: al empezar una conversación, si aún no existe la Página del registro de hoy, busca el log más reciente; si dice «No disponible: sin registro de sesiones», pregunta una sola vez, en una línea, si ese día hubo alguna conversación con algo que guardar. Si el usuario cuenta algo, apúntalo en el registro de hoy con el prefijo «(del AAAA-MM-DD, contado después)» para que la próxima revisión lo recoja; si dice que no, apunta «sin nada que guardar del AAAA-MM-DD» en el registro de hoy, para no volver a preguntar en la siguiente conversación; si no contesta, sigue. No reescribas el log de ese día. Lee también la Página del día anterior: lo apuntado allí después de la revisión anterior (entre las 23:30 y medianoche) no está en ningún log; recógelo en el de hoy, indicando que es de la noche anterior. El paso de `episodic-learner` sobre archivos modificados durante el día se hace con las Páginas editadas ese día si la herramienta da sus fechas; si no, se omite y se dice en la cobertura.

## Revisión diaria: una tarea programada

Una sola tarea ejecuta Learning y después Proyectos y Áreas sobre el mismo log, como en GPT local. Se crea desde un chat en modo Work **dentro del Proyecto del coach**, dedicado a ella. El agente no puede abrir ese chat: rellena el prompt de abajo, enséñaselo al usuario y pídele que abra un chat nuevo en modo Work dentro del Proyecto, lo pegue y revise la tarea que se crea. Si el usuario prefiere crearla en el chat actual, explícale que no debe archivarlo ni borrarlo. El motivo: la tarea se ejecuta siempre en el chat donde se creó («Se ejecuta en: El mismo chat para todas las ejecuciones»), y si ese chat se archiva o se borra, la tarea se pausa. Antes de crearla, revisa «Tareas programadas» y reutiliza una coincidencia inequívoca. Horario por defecto: 23:30 en la zona horaria de `ME.md`; comprueba la hora y la zona que muestra la tarea («Editar tarea» → «Avanzado» → «Zona horaria»). No hace falta el ordenador encendido.

Prompt (sustituye ESPACIO por el nombre del Espacio y ZONA_DE_ME por la zona horaria de `ME.md`):

> Programa una tarea diaria a las 23:30 (hora de ZONA_DE_ME), llamada «Revisión diaria del coach», que haga esto: leer en mi Espacio «ESPACIO» las Páginas «AGENTS.md», «ME.md» y los mapas; ejecutar el Learning System según la Página «AIOS/systems/learning-system.md» y después el Sistema Proyectos y Áreas según «AIOS/systems/proyectos-y-areas.md» sobre el mismo log, tomando las conversaciones del día de la Página «episodic/sesiones/AAAA-MM-DD.md» con la fecha de cada ejecución (y lo apuntado tarde la víspera), según «AIOS/chatgpt-work-web.md»; escribir solo en el log del día, en la sección Pendientes de «ME.md» y, si el seguimiento de adopción está activo, en sus Páginas «episodic/adopcion/…»; completar ambas fases antes de pedir validación y no aplicar propuestas sin mi respuesta. Si no hay novedades ni propuestas pendientes, que no me avise.

ChatGPT puede reescribir el texto de la tarea con sus palabras: revisa en «Editar tarea» que conserva las Páginas, los destinos de escritura (incluido el seguimiento de adopción) y la prohibición de aplicar propuestas. Una tarea creada antes de 2.10.0 no incluye el seguimiento de adopción: añádeselo editando la tarea. Las propuestas quedan en el log y en ese chat; el usuario puede contestarlas allí o en cualquier chat del Proyecto.

No actives a la vez esta revisión y la de otra app sobre el mismo coach.

## Verificación

- En un chat nuevo del Proyecto, comprueba que lee `ME.md` y los mapas sin pedírselo.
- Programa una ejecución única a pocos minutos vista y revisa que escribió el log del día con su cobertura y no tocó otras Páginas. Crear la tarea no demuestra que funcione.

Contrastado el 2026-11-30: Work edita una Página y la lee desde otra conversación; las instrucciones del Proyecto actúan como arranque y hacen leer la Página «ME»; dos tareas programadas, una creada fuera y otra dentro del Proyecto, escribieron en una Página a su hora (la segunda creó además una subpágina); Work copió archivos del repositorio público a Páginas nuevas conservando encabezados, listas y tablas; el modo Work no existe en Proyectos con memoria «Solo proyecto». Instalación completa desde la revisión candidata, con un perfil ficticio: 36 Páginas en un solo turno de unos cuatro minutos, entrevista, «ME.md» guardada con «¿guardo?», registro de sesiones durante la entrevista y una ejecución única de la revisión que escribió el log con cobertura «Parcial: registro de sesiones». En un chat nuevo del Proyecto, el coach leyó la ficha y los mapas sin pedírselo, apuntó en el registro una decisión, un pendiente y una preferencia y no tocó «ME.md». Sin contrastar todavía: el ofrecimiento de cierre y la pregunta por un día sin registro (2.7.1), cuántas señales se escapan en una conversación larga sin pedir el registro, varias revisiones diarias seguidas, el móvil, una cuenta Plus o Enterprise y la actualización de una instalación en la nube.

## Fuera de esta beta

En la nube no se copian `AIOS/integrations/`, `.claude/` ni `pokm/`. Sus entradas en los mapas no son huérfanas: no las retires ni las marques como error (`contenido-janitor` incluido), para que los mapas sigan coincidiendo con el repositorio en las actualizaciones.


- **pOKM**: no hay carpetas locales que mapear. No lo actives aquí.
- **Integración de Claude Code** y cualquier programa de `AIOS/integrations/`.
- **Archivos del Proyecto** como memoria: el agente no puede modificarlos y una tarea programada no los ve. No los uses para el coach.
- **Proyectos compartidos**: el coach es personal; compartir el Proyecto corta el acceso al Espacio.
- **Apagar la memoria propia de ChatGPT**: sin probar en la nube (ver Instalación). El coach no depende de ella.
