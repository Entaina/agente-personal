# Mapa de contenido

Manual del coach para moverse por esta carpeta y crear archivos en ella. Tiene dos mitades: **Navegación** (qué hay y cuándo leerlo) y **Creación** (cómo se crean archivos bien formados).

## Navegación

- `AGENTS.md` y `CLAUDE.md` — instrucciones completas de arranque, idénticas y sincronizadas. Cada app usa el nombre que reconoce; al modificar el arranque, actualiza ambos sin perder personalizaciones.
- `AIOS/entornos-locales.md` — acceso al historial y programación en Cowork, Claude Code, GPT local y Amazon Quick; léelo antes de usar esas capacidades.
- `AIOS/amazon-quick.md` — preparación de la carpeta, agente Coach, historial, rutina y límites de la app de escritorio de Quick. La versión web queda fuera.
- `AIOS/chatgpt-work-web.md` — ChatGPT Work en la nube (beta): el coach en las Páginas de un Espacio, con el arranque en las instrucciones de un Proyecto, el registro de sesiones y la revisión como tarea programada. Si el coach vive ahí, cada archivo de este mapa es una Página titulada con su ruta.
- `AIOS/claude-nube.md` — Claude en la nube (beta): el coach en Cowork o en Claude Code en la nube, con la memoria en un documento de Claude Docs, el arranque en las instrucciones de un Proyecto o en el primer mensaje, el registro de sesiones y la revisión como tarea programada. Si el coach vive ahí, cada archivo de este mapa es una pestaña de ese documento con su ruta como nombre.
- `AIOS/microsoft-copilot.md` — Microsoft 365 Copilot (beta): el coach en Copilot Cowork, con la memoria en una carpeta de OneDrive, el arranque en las instrucciones de un Proyecto de Cowork, el registro de sesiones y la revisión como automatización. Si el coach vive ahí, «esta carpeta» es esa carpeta de OneDrive.
- `AIOS/claude-code.md` — configuración y límites de Code; `AIOS/integrations/claude_code.py` genera wrappers locales, registra sesiones del proyecto y filtra su historial.
- `.claude/skills/` — wrappers nativos generados solo al configurar Code; `.claude/settings.json` conserva sus hooks y ajustes. `.claude/coach-local/` es estado técnico local, excluido de Git; el hook autorizado registra metadatos, no escribe memoria personal.
- `ME.md` — briefing del usuario: quién es, goals, preferencias, reglas, pendientes. Se lee en cada arranque.
- `projects/` — memoria de trabajo: un archivo por proyecto (resultado concreto con final), con `status: pending | working | done`. Cuando un proyecto tiene material propio pasa a carpeta, con su definición en `README.md` y el material dentro. Los `working` son el frente abierto del usuario: consúltalos al planificar o cuando el tema lo pida.
- `areas/` — memoria de trabajo: un archivo por área de responsabilidad continua (no se termina; tiene un estándar que mantener), con `status: active | archived`; igual que los proyectos, pasa a carpeta cuando tiene material. Una subárea es un área que declara su área madre en `area:`. El test proyecto/área: "¿puede acabarse?". Ambas carpetas se gestionan vía project-manager (Sistema Proyectos y Áreas).
- `knowledge/` — memoria semántica: el mundo del usuario (clientes, personas, equipo...). Archivos sueltos, sin subcarpetas; la estructura se gana cuando duele no tenerla, no antes. Se lee según el tema de la sesión.
- `pokm/` — el pOKM, si el usuario lo activó (`AIOS/systems/pokm.md`): `mapa.md` (el mapa de sus documentos: fuentes, carpetas por nivel, lo que queda fuera), `indices/` (un `index.md` por carpeta de nivel «índice») y `.estado/` (alcance y foto, gestionados por `AIOS/integrations/pokm.py`). Es un dato derivado de sus carpetas: dice dónde buscar, no lo que hay, y nunca copia su contenido. Ante un dato de su trabajo (una cifra, una fecha, una decisión) que no esté en tu memoria, búscalo con el mapa; si no aparece en un índice, abre los documentos de las carpetas de nivel «mapa» que encajen antes de decir que no existe. Para leer un Word, Excel o PowerPoint de sus carpetas, `python3 AIOS/integrations/pokm.py texto "<ruta>"`, como orden sola (sin `cd`, tuberías ni bucles: así la cubre su permiso en Claude Code); los PDF, con el lector de la app. Lo que marca como fuera no se abre aunque la respuesta esté ahí: primero se pregunta.
- `episodic/sesiones/` — solo en ChatGPT Work en la nube, en Claude en la nube y en Microsoft 365 Copilot: una Página, una pestaña o un archivo por día con las señales que el coach apunta durante cada conversación. Es la fuente del log del día donde no se pueden releer las conversaciones (`AIOS/chatgpt-work-web.md`, `AIOS/claude-nube.md`, `AIOS/microsoft-copilot.md`).
- `episodic/adopcion/` — el seguimiento de adopción (beta, skill nivel-adopcion), activado de serie salvo que el usuario lo desactive: `estado.md` con la etapa vigente y su historial, `diario/` con una ficha por día con actividad, `revisiones/` con cada revisión de etapa e `informes/` con lo que el usuario decide enviar a su entrenador. Formatos en `AIOS/skills/nivel-adopcion/references/formatos.md`. Es una nota interna en genérico: no se lee para responder sobre su trabajo.
- `AIOS/propuestas-descartadas.md` — registro de las propuestas que el usuario rechazó y que no corregían un hecho ni eran una regla. Los learners lo consultan antes de proponer, para no repetir lo descartado.
- `episodic/logs/` — memoria episódica: un log por día (`AAAA-MM-DD.md`), compuesto por el episodic-learner. Los logs de días anteriores son historia: no se reescriben, salvo sus estados de consolidación/propuestas al resolverlas. A petición explícita del usuario, episodic-learner puede completar el día solicitado conservando lo existente y los estados de las propuestas.
- `AIOS/` — memoria procedural: este mapa, `mapa-skills.md`, `Templates/` (plantillas), `skills/` (un directorio por skill, con su `SKILL.md` dentro), `systems/` (una nota por sistema) y `VERSION.md` (versión instalada del coach; la mantiene la actualización, no se edita a mano).

### Reglas de escritura

- El único que escribe sin permiso es el **episodic-learner**, y solo en sus dos destinos: el log del día (o el día histórico solicitado explícitamente) y la sección Pendientes de `ME.md`. Excepción: con el pOKM activo, su mantenimiento diario escribe solo en `pokm/` y en la sección `## pOKM` del log del día, dentro del alcance que decidió el usuario. Otra, solo en ChatGPT Work en la nube, en Claude en la nube y en Microsoft 365 Copilot: el coach apunta sin pedir permiso las señales de cada conversación en el registro de sesiones del día (`episodic/sesiones/`); en Copilot, la aprobación que pide la propia herramienta al escribir no cuenta como pedir permiso. Y salvo que el usuario haya desactivado el seguimiento de adopción, nivel-adopcion escribe sin pedir permiso solo en `episodic/adopcion/`.
- Al resolver una propuesta que el usuario descarta, la línea de `AIOS/propuestas-descartadas.md` forma parte de cerrarla, como su estado en el log: no pide otra firma. Los rechazos no se apuntan en `ME.md`.
- `projects/`, `areas/`, `knowledge/`, `AIOS/` y el resto de `ME.md` cambian únicamente con confirmación explícita del usuario.
- Skills y sistemas se crean solo vía **skill-builder**.

### Mantenimiento

Cada archivo nuevo en `projects/`, `areas/` o `knowledge/` se registra en este mapa (sección Navegación) al crearse. Un proyecto o área en carpeta tiene una sola entrada, la de su `README.md`; el material de dentro no necesita entrada propia. Si el mapa no lo menciona, no existe. El drift lo caza **contenido-janitor**.

## Creación

- **Todo archivo nuevo parte de una plantilla de `AIOS/Templates/`. Lee el archivo de la plantilla cada vez — no la reconstruyas de memoria.** Las plantillas cambian; el archivo es la fuente de verdad.
- Lista el árbol antes de colocar un archivo nuevo: que no caiga en la capa equivocada.
- Fechas siempre completas y en la zona horaria del usuario (línea «Zona horaria» de `ME.md`; `Europe/Madrid` si falta): `AAAA-MM-DD` en frontmatter, `AAAA-MM-DD HH:MM` en señales.
- Usa las palabras del usuario cuando existan. No las reescribas.

### Plantillas disponibles

| Tipo de archivo | Plantilla | Destino |
| --- | --- | --- |
| Cualquier nota de knowledge (fallback universal) | `AIOS/Templates/base-template.md` | `knowledge/` |
| Proyecto | `AIOS/Templates/project-template.md` | `projects/` |
| Área de responsabilidad | `AIOS/Templates/area-template.md` | `areas/` |
| Persona (jefe, equipo, cliente) | `AIOS/Templates/persona-template.md` | `knowledge/` |
| Log diario | `AIOS/Templates/log-template.md` | `episodic/logs/` |
| Seguimiento de adopción (estado, ficha, revisión, informe) | `AIOS/skills/nivel-adopcion/references/formatos.md` | `episodic/adopcion/` (solo vía nivel-adopcion) |
| Skill | `AIOS/Templates/skill-template.md` | `AIOS/skills/{nombre}/SKILL.md` (solo vía skill-builder) |
| Sistema | `AIOS/Templates/system-template.md` | `AIOS/systems/` (solo vía skill-builder) |

Cuando ninguna especializada encaje, usa `base-template.md`.

### Estados

- Propuesta: `pendiente` → `incorporada` o `descartada`.
- Log: `consolidado: pendiente` → `consolidado: sí` (lo marca el Learning System al resolver sus propuestas).
- Proyecto: `status: pending | working | done`.
- Área: `status: active | archived`.
- Skill: `metadata.status: active | draft | retired`. La `description` es el campo que más trabaja — vaga = skill muda — y lleva dentro las frases de disparo, con la voz real del usuario.
