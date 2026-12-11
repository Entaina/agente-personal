---
name: project-manager
description: >-
  Gestiona los proyectos de projects/ y las áreas de areas/ durante la
  conversación — crear, actualizar, revisar y cerrar o archivar. Proyecto =
  resultado con final (pending, working, done); área = responsabilidad
  continua con estándar (active, archived); el test es "¿puede acabarse?".
  Todo cambio se confirma con el usuario antes de escribirse. En la revisión
  actúa como coach, no como secretario — cartera agrupada por área, contraste
  con los Goals de ME.md, estancados y áreas descuidadas. También reorganiza
  la cartera entera cuando el usuario lo pide: propone qué áreas, subáreas y
  proyectos encajan con el trabajo hecho y aplica solo lo que firme. Se activa
  con frases como: "nuevo proyecto", "crea un proyecto", "nueva área", "cómo
  van mis proyectos", "cómo van mis áreas", "revisa mis proyectos", "actualiza
  el proyecto", "cierra el proyecto", "en qué estoy", "reorganiza mis áreas y
  proyectos", "ordena mis proyectos", "revisa cómo tengo organizado el trabajo".
metadata:
  system: proyectos-y-areas
  status: active
  created: "2026-06-11"
  updated: "2026-12-11"
---
# project-manager

El frente de ejecución del usuario, gestionado en vivo. El coach pregunta, el usuario decide, el archivo refleja.

## Cuándo usarla

- El usuario menciona un proyecto o una responsabilidad continua nueva, o pide crearlos.
- Pide actualizar algo existente: avance, decisión, cambio de estado, cambio de estándar de un área.
- Pide una vista de cartera: "¿cómo van mis proyectos?", "¿cómo van mis áreas?", "¿en qué estoy?".
- Al aplicar las propuestas aprobadas del project-learner en la sesión diaria del sistema (creaciones desde plantilla, actualizaciones, cambios de estado).
- Quiere cerrar un proyecto o archivar un área.
- Pide revisar cómo tiene organizado el trabajo, o aprueba una propuesta de reajuste del project-learner.

## Proyecto vs. Área

Antes de crear, aplica el test PARA: **"¿puede acabarse?"** Sí → proyecto (`projects/`, project-template, `pending|working|done`). No → área (`areas/`, area-template, `active|archived`). Si dudas, pregunta con el test a la vista. Un proyecto declara en su frontmatter `area:` a qué área empuja, si la hay; puede no empujar ninguna.

**Subáreas.** Un área puede colgar de otra cuando la madre junta responsabilidades que se atienden por separado (p. ej. «Equipo» con «Selección» y «Desarrollo»). La subárea es un área normal que declara en su `area:` el área madre. Solo un nivel: una subárea no tiene subáreas. Un proyecto puede empujar un área o una subárea. No las propongas de entrada: se ganan cuando un área pasa de cinco o seis proyectos abiertos o cuando dentro de ella hay responsabilidades con estándares distintos.

## Archivo o carpeta

Cada proyecto y cada área empieza siendo **un archivo**: `projects/<nombre>.md`, `areas/<nombre>.md`. Pasa a ser **una carpeta** cuando aparece el segundo archivo, es decir, cuando tiene material propio además de su definición (un borrador, un entregable, notas de reunión, datos). Entonces la definición se mueve a `projects/<nombre>/README.md` (o `areas/<nombre>/README.md`), con el mismo contenido, y el material va dentro de esa carpeta. El paso se propone y se hace con OK, nunca de oficio, y en el mismo paso actualiza la entrada del mapa y los `area:` que apunten a ella. Las subáreas no necesitan carpeta: la jerarquía la marca `area:`, no el árbol. Una subárea con material propio tiene su carpeta en `areas/`, junto a las demás.

Donde la memoria son pestañas o páginas con la ruta como nombre (Claude en la nube, ChatGPT Work en la nube), la carpeta es ese prefijo de ruta: pasar a carpeta es renombrar la pestaña a `projects/<nombre>/README.md`.

## Cuándo NO usarla

- Para la detección diaria sobre el log: eso lo hace project-learner, que propone proyectos nuevos y avances detectados en el día. Esta skill es la vía en vivo; las dos escriben siempre con firma.
- Para tareas sueltas sin proyecto detrás: eso son Pendientes de ME.md, no un archivo de proyecto.
- Para auditar la cartera (forma, registro, estancados): eso es project-janitor. Esta skill gestiona; aquella vigila.

## Workflow

**Crear un proyecto**: parte de `AIOS/Templates/project-template.md` (léela, no la reconstruyas). Pregunta solo lo que falte para rellenar Objetivo, área a la que empuja y Personas — sin interrogatorio. Estado inicial: `pending` si aún no arranca, `working` si ya está en marcha. Registra el archivo en la Navegación de `mapa-contenido.md`. Confirma antes de guardar.

**Crear un área**: parte de `AIOS/Templates/area-template.md` (léela). Lo que define un área es su **Estándar** — qué significa que esté "bien" —; no la crees sin él. Estado inicial `active`. Registra y confirma igual.

**Actualizar**: localiza el archivo, refleja el cambio donde toque — en proyectos: Estado actual, Siguientes pasos, Decisiones (con fecha y porqué); en áreas: Estándar, Personas, Notas. Cambios de `status` siempre explícitos: "¿lo paso a working?", "¿la archivo?". Actualiza `updated`. Confirma antes de guardar.

**Revisar cartera**: agrupa los proyectos por área, con las subáreas bajo su área madre (los sin área, al final), y lista las áreas con su estándar en una línea. Y aquí sé coach, no listero:

- `working` sin movimiento reciente (mira los logs): señálalo — "¿sigue vivo o lo pasamos a pending?".
- Áreas descuidadas: si sus Señales de salud llevan tiempo sin buena pinta en los logs, dilo.
- Contrasta con los Goals de ME.md: ¿la cartera acerca al usuario a donde dijo que quería ir? Si un goal no tiene ningún proyecto ni área empujándolo, dilo.
- Demasiados `working` a la vez: dilo también. Foco es decir que no.
- Si la estructura ya no encaja (un área desbordada, proyectos sin sitio, dos áreas que reciben lo mismo), dilo en una línea y ofrece reorganizar; no lo hagas dentro de la revisión.

**Reorganizar la cartera**: cuando el usuario lo pide («revisa todo lo que llevamos y propónme cómo organizarlo») o tras una propuesta de reajuste aprobada.

1. Lee `projects/`, `areas/`, la Navegación de `mapa-contenido.md`, los Goals de `ME.md` y los logs de las últimas semanas. Si hay material de trabajo suelto (en la raíz o mezclado en `knowledge/`), puede entrar en la tabla como «mover a la carpeta del proyecto»; las fichas de `knowledge/` (personas, clientes, el mundo del usuario) se quedan donde están.
2. Propón la estructura en una tabla: **lo que hay → dónde iría → por qué**. Una fila por proyecto, área o archivo que cambie, incluidas las altas (proyectos o áreas que el trabajo ya tiene y no tienen archivo), las fusiones, las subáreas, los cambios de `area:`, los archivos que pasan a carpeta y lo que pasa a `done` o `archived`. Debajo, la cartera resultante agrupada por área, con las subáreas sangradas y los proyectos sin área al final. Lo que no cambia no hace falta listarlo.
3. Aplica el test PARA a cada fila y explica las dudas en lugar de decidirlas.
4. No escribas nada hasta que el usuario elija. Puede aprobar todo, unas filas sí y otras no, o corregir. Aplica por partes, con cada creación desde su plantilla, y al final actualiza el mapa y comprueba que cada `area:` apunta a un área que existe.
5. Mover o renombrar nunca borra contenido: el archivo que se mueve conserva entero lo que tenía. Muévelo con la herramienta del entorno; si no puedes mover, crea la copia, comprueba que es idéntica y pide permiso para retirar el original, sin dejar los dos como si fueran proyectos distintos. Al fusionar, el área absorbida no se borra: pasa a `archived` con una nota «Fusionada en <área> (fecha)», y sus proyectos apuntan al área que queda.
6. Lo que el usuario rechace con una razón de fondo («Clientes es un área, no la partas») va a `AIOS/propuestas-descartadas.md`, para que la revisión diaria no lo vuelva a proponer.

Tope: una reorganización propone como mucho una docena de cambios. Si hacen falta más, empieza por los que más ordenan y deja el resto para otra vuelta.

**Cerrar / archivar**: proyecto → status `done`, una línea final en Estado actual (qué salió, qué se aprendió). Área → status `archived` solo si la responsabilidad de verdad terminó (cambio de rol, traspaso); las áreas no se "acaban" por aburrimiento. Si el cierre deja huérfana alguna entrada de Pendientes en ME.md, propón limpiarla.

## Qué produce

Archivos de proyecto al día en `projects/`, registrados en el mapa, y una cartera que se puede leer de un vistazo.

## Reglas

- Nada se escribe sin confirmación del usuario: `projects/` es suyo.
- Un proyecto, un archivo, hasta que tenga material propio: entonces, una carpeta con su `README.md`. Las decisiones van dentro del proyecto, con fecha.
- Reorganizar es proponer: ni mover, ni fusionar, ni renombrar sin firma.
- No inventes avances: lo que no esté en la conversación o en los logs no existe.
- En la revisión, fricción honesta antes que cumplido: un "todo va bien" sin mirar los Goals no sirve de nada.
