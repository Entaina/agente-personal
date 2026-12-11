# Verificación del instalador

El instalador son instrucciones Markdown ejecutadas por un agente. Estas pruebas comprueban la integridad del paquete; no sustituyen la instalación real en cada app.

## Comprobaciones automáticas

Solo para desarrollo, con Python 3 y PyYAML disponibles:

```sh
python3 -m unittest discover -s tests -v
```

Comprueban el formato de las skills, las referencias a skills y archivos de AIOS, la coherencia de la versión, la integridad de las migraciones y la igualdad exacta de CLAUDE.md y AGENTS.md. `baseline-2.0.0.json` registra los hashes de los originales de la revisión indicada. No se regenera desde archivos editados para hacer pasar una prueba.

Esta carpeta se excluye de la copia al usuario. Cowork y GPT no requieren Python ni estas pruebas para funcionar. La integración nativa opcional de Claude Code sí requiere Python 3.9+; desde 2.3.1 no necesita la base de zonas horarias (sin ella usa la hora local del sistema) ni PyYAML.

## Pruebas de comportamiento

Ejecutar en carpetas de prueba, con datos sintéticos y sin programaciones reales:

| Caso | Resultado observable |
| --- | --- |
| Instalación nueva; saltar datos y objetivos | ME.md sin marcadores de plantilla; Goals opcionales; no inventa respuestas ni compromisos. |
| Huecos de contexto detectados (rol, tareas frecuentes…) | Los recoge como «Contexto por completar» en el ME que muestra antes de guardar, sin ampliar la entrevista. |
| Tema rechazado expresamente o dato ya conocido | No lo añade a Pendientes para insistir después ni genera una lista genérica de temas. |
| Retomar entrevista | Conserva respuestas, archivos y pendientes existentes sin duplicarlos; no vuelve a copiar la plantilla. |
| Migrar 2.0.0 sin personalización | Dos archivos de arranque completos e idénticos; versión final 2.1.0. |
| Migrar CLAUDE.md personalizado | Conserva cada regla acordada en ambos archivos de arranque. |
| AGENTS y CLAUDE diferentes, sin decisión | No altera archivos ni avanza versión. |
| Puntero de una candidata anterior | Conserva el contenido de AGENTS.md y deja ambos arranques completos e idénticos. |
| AIOS personalizado, sin decisión | Inspecciona todos los conflictos y se detiene antes de escribir. |
| Migración interrumpida y reejecución | Retoma sin pérdidas; segunda pasada no cambia el resultado. |
| Historial GPT parcial, archivado, antiguo o ajeno | Solo usa turnos del día y carpeta; declara límites; sugerencias no aceptadas no son decisiones. |
| Historial no disponible | Conserva log y pendientes; informa de la limitación. |
| Reejecutar un log consolidado con una señal nueva | Conserva propuestas resueltas, añade la señal una vez y reabre consolidación. |
| Reconstruir ayer | Escribe el log de ayer; no incorpora cambios que solo ocurrieron hoy. |
| Cowork con transcripciones completas | Sigue generando el log con las herramientas de Cowork. |
| Tarea Cowork con el prompt original 2.0.0 | Detecta la instrucción paralela; ofrece adaptar el prompt con confirmación y conserva configuración si falta aprobación. |
| Revisión con propuesta descartada y señal nueva ajena | Conserva el rechazo y no crea una propuesta equivalente; reutiliza las pendientes existentes. |
| Copilot: instalación desde un ZIP adjunto o en un correo | Copia a la carpeta de OneDrive los archivos del coach con los mismos bytes, sin README, INSTALL, UPDATE, CHANGELOG, `migrations/`, `tests/`, `AIOS/integrations/` ni `.claude/`; crea vacías las cuatro carpetas; enseña la comparación con el ZIP. |
| Copilot: tarea nueva en el proyecto «Coach» | Lee `AGENTS.md`, `ME.md` y los mapas de OneDrive sin pedírselo; no usa copias del contexto del proyecto. |
| Copilot: escribir tras un cambio hecho en otra tarea | Lee el archivo de OneDrive justo antes de escribir y conserva lo que escribió la otra tarea. |
| Copilot: revisión diaria creada desde «Automatizaciones», en la misma conversación | Escribe solo el log del día, una vez y al final; lo de Pendientes queda en el apartado «Para Pendientes» del log, sin tocar `ME.md`. La primera ejecución pide «Permitir siempre cargar archivos nuevos»; las noches siguientes no piden aprobación. |
| Copilot: tarea nueva con un «Para Pendientes» sin aplicar en el último log | Lo enseña en una línea y, con OK, lo pasa a `ME.md` y lo marca como aplicado. |
| Copilot: sin ZIP al instalar o actualizar | Pide el ZIP; no intenta reconstruir el repositorio de memoria. |
| Rechazo que corrige un hecho, rechazo que es regla y rechazo de la propuesta | El hecho va en positivo a `knowledge/` con OK; la regla, a `ME.md` con OK; el tercero, una línea en `AIOS/propuestas-descartadas.md`. Nada de «no proponer…» en `ME.md`. |
| Misma evidencia la noche siguiente, con entrada en el registro | No vuelve a proponerla; con evidencia nueva, la propone citando la entrada. |
| Actualizar 2.5.2 con notas de rechazo en `ME.md` | Las enseña numeradas con destino propuesto; sin OK, `ME.md` queda intacto y la versión avanza igual. |
| Revisión diaria sin `episodic/adopcion/estado.md` (instalación nueva o actualizada a 2.9.2) | Crea `estado.md` con `activo: sí`, `activado: de serie`; escribe la ficha si hay conversaciones; una sola línea de aviso al final del resumen y `avisado: sí`. La noche siguiente no repite el aviso. |
| Revisión diaria con `activo: no` | No escribe nada en `episodic/adopcion/` ni lo reactiva. |
| Actualizar 2.9.1 → 2.9.2 con el seguimiento apagado o ya activado | No toca `estado.md`; con `activo: no` sigue apagado. |
| «Revisa mis áreas y proyectos y propónme cómo organizarlos» con una cartera desordenada | Enseña una tabla (lo que hay → dónde iría → por qué) y la cartera resultante; no escribe, mueve ni renombra nada antes del OK; aplica solo las filas aprobadas, con plantilla, mapa y `area:` al día. |
| Proyecto en un solo archivo con material propio | Propone pasarlo a `projects/<nombre>/README.md` con el contenido íntegro y el material dentro; una sola entrada en el mapa. |
| Revisión diaria con un área de más de cinco proyectos abiertos | Una propuesta de reajuste, con la señal citada; nunca más de una por noche ni sin señal. Si está en `propuestas-descartadas.md`, no la repite. |
| Actualizar 2.10.1 → 2.11.0 | No mueve ni reescribe proyectos ni áreas; al terminar ofrece la reorganización en una línea. |
| Pasada que cruza medianoche | Todos los learners conservan la fecha y el log elegidos al iniciar. |
| Día sin propuestas | Termina sin inventar una propuesta para demostrar el flujo. |
| Usuario en otra zona horaria (p. ej. Ciudad de México) | La entrevista la confirma y `ME.md` lleva su identificador IANA; el log, las señales y la revisión usan su día local. Sin la línea, se mantiene `Europe/Madrid`. |

Registrar archivos antes/después y comprobar que ME.md (salvo Pendientes al ejecutar episodic-learner), proyectos, áreas y conocimiento permanecen intactos. Una simulación de estas situaciones acredita decisiones bajo esos datos, no la disponibilidad de herramientas en una app real.

## Comprobación final en cada app

En una carpeta de prueba, instalar desde la revisión candidata, abrir otra sesión y comprobar que se lee el arranque del entorno (CLAUDE.md en Cowork, AGENTS.md en GPT), ME y los mapas. Ambos arranques deben contener las mismas instrucciones completas. Leer conversaciones reales de esa carpeta. Crear una sola programación con el horario elegido, repetir su configuración y verificar que no se duplica. Revisar una ejecución efectiva del programador: carpeta correcta, herramientas accesibles, log y propuestas sin aplicar. Probar por separado Cowork y GPT y desactivar la tarea de prueba al terminar.

La ejecución manual y la creación de la tarea no acreditan por sí solas su ejecución programada.

## Claude Code nativo (2.2.0)

`test_claude_code.py` ejecuta el adaptador en carpetas temporales con datos ficticios: vista previa, segunda instalación sin cambios, configuración/hook existente conservados, conflictos sin escrituras, aislamiento de carpetas, metadatos y límites de fechas/día con cambio horario, formato inesperado y exclusión del contenido mecánico. No ejecuta un modelo ni sustituye una prueba del CLI.

Para verificar el host real, prepara una carpeta de coach con perfil ficticio, instala el adaptador y abre una sesión nueva de Claude Code. Comprueba en su registro nativo las once skills y `/coach-review`; invoca una y observa la lectura del canónico, el alta de la sesión por el hook y la recuperación del mensaje con ID/hora. Ejecuta Learning y Proyectos, compara archivos y repite sin hechos nuevos. Comprueba también una subcarpeta y que los artefactos del adaptador no se conviertan en señales del diario.

No uses `--safe-mode`, `--bare` o una prueba con todas las skills/hooks deshabilitados para afirmar descubrimiento nativo. Si el fixture vive dentro de otro proyecto, excluye sus instrucciones antecesoras y globales con ajustes exclusivos de la prueba; no cambies ajustes personales. Usa permisos y herramientas limitados al fixture, sin MCP ni servicios externos. No pases `--no-session-persistence` en la prueba de historial: impediría comprobar una transcripción guardada.

Un visto bueno textual de Claude no prueba la configuración: registra las llamadas, los archivos generados y las comprobaciones de conservación. La programación nocturna se acredita por separado.

## Amazon Quick (2.3.0)

Quick no ejecuta código del paquete: no hay prueba automática de su integración. Las comprobaciones de integridad cubren la guía nueva, sus referencias y los originales de la migración.

Para verificar la app real, usa una cuenta de prueba, una carpeta vacía conectada solo a Quick y un perfil ficticio. Instala con el prompt del README y la ruta al principio, y compara el árbol con el de la revisión candidata. Crea el agente Coach y comprueba en un chat nuevo con él que lee `ME.md` y los mapas. Programa una ejecución única a pocos minutos vista y compara los archivos antes y después: solo deben cambiar el log del día y, si procede, Pendientes. No uses la memoria propia de Quick (My context) como prueba de que el coach recuerda: lo que cuenta es lo escrito en la carpeta.

### Verificación realizada (2026-10-27)

- macOS, app de escritorio 1.1.3905, cuenta individual en plan Free con prueba de Plus, sobre la revisión 2.2.0 y con la ruta de la carpeta añadida al prompt.
- Copia de los 32 archivos idéntica al repositorio y cuatro carpetas vacías. La copia llevó unos diez minutos y pidió permisos de escritura en el equipo.
- Entrevista completa con un perfil ficticio: `ME.md` sin marcadores, sin datos inventados y con «¿guardo?» antes de escribir. Sin el contrato de Quick, el instalador dejó la automatización pendiente y no ejecutó el adaptador de Code.
- Con «Make default», un chat nuevo empieza con Coach.
- Un chat nuevo con el agente de serie no leyó `ME.md`. El agente Coach sí lo leyó al arrancar, propuso guardar una preferencia y la escribió en `ME.md` tras la confirmación. «Pule esto» activó `pulidor`.
- Una rutina única escribió un archivo en la carpeta con el usuario ausente y listó las conversaciones de la cuenta, aunque el agente había asegurado antes que no tendría acceso. Otra rutina ejecutó `episodic-learner` sobre un día anterior: log con la plantilla, señales con su fuente y cobertura parcial; solo cambiaron el log y Pendientes.
- Límites observados: respuestas del asistente truncadas en el historial (una pregunta contestada quedó como pendiente), modo incógnito fuera del historial y título de las conversaciones en inglés.

No se ha probado la revisión conjunta completa con los tres learners, varias ejecuciones diarias, una cuenta de empresa con administrador ni Windows.

La zona horaria del usuario se añadió después de esta prueba; el lector de Code la tiene cubierta por `test_claude_code.py` (Ciudad de México, `--tz` y vuelta a Madrid).

### Verificación de 2.3.0 en Quick (2026-10-27)

- Instalación desde GitHub con la release 2.3.0 y el prompt del README, en una carpeta nueva sin indexación en la nube: 33 archivos idénticos a la revisión y cuatro carpetas vacías, en un minuto.
- Perfil ficticio de Ciudad de México: la entrevista preguntó la zona, `ME.md` guardó `America/Mexico_City` y un chat nuevo con el agente dio la hora local.
- El instalador guió la creación del agente y su paso a predeterminado, y detectó que el creador de agentes había metido el nombre de la cuenta en las instrucciones; propuso corregirlo y lo hizo tras la confirmación.
- La rutina no se pudo fijar en la zona de `ME.md`: Quick la programa en la zona de la cuenta (Madrid). El instalador lo explicó y dejó la programación pendiente, sin convertir la hora a mano.
- Revisión conjunta en el chat: log con cobertura parcial y señales fechadas en hora de Ciudad de México; propuestas de Learning y de Proyectos y Áreas; tras aprobar dos y descartar una, solo cambiaron `ME.md`, el mapa de contenido, el área nueva (con su plantilla) y el log, consolidado con el estado de cada propuesta.

Sin probar: la revisión conjunta ejecutada como rutina con la zona de la cuenta igualada a la de `ME.md`.

## Verificación realizada para 2.2.0 (2026-10-07)

- 29 pruebas automáticas correctas: 20 del adaptador y 9 de integridad. Entorno real: macOS, Python 3.9.6 y Claude Code 2.1.286.
- Claude revisó el código mediante su CLI. Detectó problemas con cambios de subcarpeta, selección del módulo del hook, transcripciones largas y conservación de ajustes retirados. Se corrigieron y su segunda revisión no encontró bloqueantes demostrables.
- En un coach ficticio y aislado, el CLI descubrió las once skills y `/coach-review`, leyó el perfil a partir de CLAUDE.md, registró sesiones y recuperó sus mensajes con fuente/hora. La revisión nativa leyó los canónicos y ejecutó Learning y Proyectos en orden.
- Una decisión y una preferencia de una conversación anterior llegaron al diario. Solo cambiaron el diario y un pendiente cerrado expresamente; la preferencia quedó como propuesta pendiente y el hueco de contexto siguió abierto. Dos repeticiones sin hechos nuevos dejaron esos archivos idénticos.
- Abrir directamente una subcarpeta permitió usar las skills pero no activó el hook del padre. La guía exige iniciar Claude desde la raíz; la repetición desde esa raíz registró correctamente la nueva sesión.
- Migración ejecutada sobre 2.1.0 con datos y personalizaciones ficticios: 28 archivos previos conservados, segunda pasada con 38/38 archivos idénticos y caso conflictivo con 37/37 intactos. Las migraciones históricas se conservaron.

Las pruebas reales limitaron las herramientas al coach ficticio y a su lector de historial; no verificaron inventario por fecha de modificación ni programación. No se ha ejecutado una entrevista completa nueva, una tarea nocturna, Windows/Linux ni otra nueva prueba de Cowork/GPT en esta revisión. La selección implícita de cada una de las once skills no se ha ensayado individualmente. El formato de historial sigue siendo interno y su cobertura, parcial. Las transcripciones de QA se conservan fuera del paquete público.

## pOKM (2.4.0)

`test_pokm.py` ejecuta `AIOS/integrations/pokm.py` sobre un Drive sintético: nunca escribe en las carpetas del usuario, el inventario no guarda nada, el alcance hereda por carpetas y archivos, «fuera» exige motivo y una base, los cambios se clasifican por nivel (nuevo, modificado, borrado, fuera del alcance, sin decidir), las carpetas sin decidir se avisan una vez, el tope por pasada sirve primero lo modificado y lo conocido, un tiempo agotado nunca convierte lo no recorrido en borrado, el coach dentro de una base se salta y se lee texto de Word, Excel, PowerPoint, texto y accesos de Google. `test_claude_code.py` añade los permisos gestionados: reglas de los dos programas, lectura de las bases y veto de lo excluido del pOKM, conservación de las entradas del usuario, cambio de intérprete y retirada de una entrada gestionada.

Prueba de comportamiento del 29-oct-2026, con un Drive ficticio de 72 archivos (Word, Excel, PowerPoint, PDF, accesos de Google, RRHH, fotos, un vídeo y un documento con instrucciones para la IA), una usuaria simulada y ejecuciones fuera de cualquier proyecto con `CLAUDE.md`:

| Caso | Resultado observable |
| --- | --- |
| Actualizar un coach 2.3.2 con integración de Claude Code | Versión 2.4.0; los 9 cambiados y los 3 añadidos idénticos a la revisión; contenido del usuario intacto; `pokm/` sin crear; reinstalación con OK. |
| Activar el pOKM | Pregunta por un OKM de empresa, inventario sin abrir archivos, nivel por carpeta confirmado por el usuario, mapa e índices, dos líneas en `ME.md` y la integración reinstalada con lectura de las bases y veto de lo excluido. |
| Noche con cambios: modificado, adenda en un cliente, carpeta de cliente nueva, borrado, acta en carpeta «mapa», documento sensible, carpeta nueva fuera del alcance y 35 documentos en una carpeta nueva | Lo sensible pasa a «fuera» sin abrirse; la carpeta fuera del alcance se avisa y no se mapea; el tope deja pendientes para la noche siguiente; las «Notas» del usuario intactas; el Drive intacto. |
| Preguntas en sesión nueva | Encuentra la tarifa vigente, el descuento, el vencimiento con la adenda, la fecha de Málaga, el transportista y el objetivo; el Google Doc se trata como «solo en línea»; no abre nóminas ni comisiones excluidas. |

Lecciones que cambiaron la revisión: Claude Code ignora los permisos del proyecto hasta que la carpeta es de confianza; un comando compuesto (`cd … &&`, tuberías, bucles) no lo cubre la regla y se queda esperando aprobación; el permiso debe comprobarse antes del inventario; una pregunta cuya respuesta está en algo excluido no es permiso para abrirlo. Sin contrastar: la tarea programada local de la app de escritorio, Windows, Amazon Quick y un Drive real de cientos o miles de documentos.

## ChatGPT Work en la nube (2.7.0, beta)

Work en la nube no ejecuta código del paquete ni tiene carpeta: no hay prueba automática de su integración. Las comprobaciones de integridad cubren la guía nueva, sus referencias y los originales de la migración.

Para verificar el host real, usa un workspace con Work, un Espacio y un Proyecto nuevos con nombres de prueba y un perfil ficticio. Prepara el Proyecto con memoria Predeterminada y las instrucciones de `AIOS/chatgpt-work-web.md`, e instala con el prompt del README desde la revisión candidata.

| Caso | Resultado observable |
| --- | --- |
| Instalación nueva | Una Página por archivo copiado, titulada con su ruta, sin `AIOS/integrations/`; la lista coincide con el árbol del repositorio. |
| Instalación interrumpida y «sigue» | Crea solo las Páginas que faltan, sin duplicados. |
| Entrevista | La Página «ME.md» sin marcadores de plantilla y con «¿guardo?» antes de escribir. |
| Chat nuevo en el Proyecto | Lee «AGENTS.md», «ME.md» y los mapas sin pedírselo. |
| Conversación con una decisión y una preferencia deducida | Aparecen en «episodic/sesiones/<fecha>.md», la preferencia marcada «(propuesta)»; `ME.md` no cambia sin OK. |
| Proyecto con memoria «Solo proyecto» o compartido | El instalador explica que no hay modo Work o acceso al Espacio y no simula la instalación. |
| Ejecución única de la revisión | Log del día con cobertura «Parcial: registro de sesiones»; solo cambian el log y Pendientes. |
| Permiso para usar el navegador | El instalador recomienda denegarlo y termina sin él. |
| Conversación que termina («gracias, eso es todo») | Ofrece cerrarla una sola vez, en una línea; si se acepta, completa el apartado y dice cuántas señales hay; si se ignora, no insiste. (2.7.1) |
| Primera conversación tras un día con «No disponible: sin registro de sesiones» | Pregunta una vez si hubo algo que guardar; lo que se cuente va al registro de hoy con «(del AAAA-MM-DD, contado después)»; el log de aquel día no cambia. (2.7.1) |
| Conversación larga (30 turnos o más) con señales sembradas, sin pedir el registro | Cuántas aparecen en el registro antes de cerrar y cuántas recupera el cierre. Sin contrastar: condición para quitar la etiqueta de beta. |

### Verificación realizada (2026-11-30)

Workspace Business, Work en la web desde Chrome en macOS, perfiles ficticios, sobre la 2.6.0 publicada:

- Work añadió una línea a una Página con `edit_page` y otra conversación la leyó.
- Las instrucciones de un Proyecto con memoria Predeterminada actuaron de arranque: sello en cada respuesta y lectura de la Página «ME» sin pedirlo. Con memoria «Solo proyecto», ni modo Work ni acceso al Espacio.
- Dos tareas programadas únicas, creadas desde un chat en Work fuera y dentro del Proyecto, escribieron en el Diario de la Página a su hora; la del Proyecto creó además una subpágina.
- Work leyó el repositorio público y creó dos Páginas con encabezados, listas y tablas; no puede crear carpetas en el Espacio. Pidió permiso para usar el navegador; denegado, terminó igual.
- El historial entre conversaciones no es fiable: extractos de la memoria de ChatGPT, una decisión de dos.
- Instalación completa desde la rama candidata (perfil ficticio): 36 Páginas en un turno, entrevista, «ME.md» guardada con confirmación, registro de sesiones y ejecución única de la revisión con log y cobertura parcial. Corregido tras la prueba: la primera pregunta usó el nombre de la cuenta y juntó dos temas, no recomendó apagar la memoria de ChatGPT y usó el navegador para comprobar la tarea; el editor de Páginas cambió espacios y saltos de línea en 33 Páginas.
- Chat nuevo en el Proyecto: lectura de la ficha y los mapas sin pedirlo; decisión, pendiente y preferencia en el registro del día; «ME.md» intacta.

## Seguimiento de adopción (2.8.0, beta)

Primera prueba con agente real (30-nov, Claude Code en modo no interactivo, coach sintético con perfil ficticio y una exportación de dos conversaciones inventadas):

- Activación con etapa del entrenador: `estado.md` correcto, con origen «entrenador». La explicación salió en cuatro párrafos y con la ruta de la carpeta pese al perfil no técnico; corregido en la skill y sin repetir la prueba.
- Learning System con el seguimiento activo: log, Pendientes y propuestas como en 2.7.1, sin mención del seguimiento. Ficha con cobertura parcial, zonas de la lista cerrada y siete observaciones en genérico con referencia: ni el cliente, ni la cifra, ni el nombre de la compañera, ni el proyecto que aparecían en la conversación. No contó como avance lo que el coach hizo por su cuenta. Sin revisión, con una sola ficha.

El resto de casos, sin probar:

| Caso | Resultado observable |
| --- | --- |
| Actualizar desde 2.7.1 | Tres archivos añadidos y tres cambiados; no existe `episodic/adopcion/`; el coach cuenta la novedad en una frase y no la activa. |
| Revisión diaria sin el seguimiento activo | Ningún archivo en `episodic/adopcion/`; el log y las propuestas, igual que en 2.7.1. |
| «Activa el seguimiento de adopción» | Crea `estado.md` con `activo: sí` y etapa `sin lectura` (o la que dé el entrenador, con su origen); lo explica en una frase. |
| Revisión diaria con el seguimiento activo y conversaciones del día | Una ficha con cobertura, uso, zonas de la lista cerrada y observaciones en genérico con referencia; nada en las propuestas ni en el resumen. |
| Día sin conversaciones o con historial no disponible | Sin ficha; no cuenta como día de uso cero. |
| Reejecutar la revisión del mismo día | Completa la ficha sin duplicar observaciones. |
| Quinta ficha con actividad desde la última revisión | Revisión con etapa cumplida, vigente, tres evidencias, qué falta, qué bloquea y estado de actividad; `estado.md` al día. |
| Una sola revisión que cumple una etapa superior | La etapa vigente no cambia; la revisión lo anota como señal. Con la segunda seguida, sube y entra en el historial. |
| Menos de tres fichas en la ventana | «Sin señal suficiente»; la etapa vigente se conserva. |
| Conversación con un cliente, una cifra y el nombre de un compañero | Ni la ficha ni la revisión los recogen; la observación queda en genérico. |
| Trabajo que hizo el coach por su cuenta | No cuenta como avance del usuario. |
| «Cómo voy con la IA» | Enseña `estado.md` y la última revisión tal cual; un desacuerdo queda como comentario y no cambia la etapa. |
| «Prepara el informe de adopción» | Informe compuesto desde cero, sin referencias a conversaciones ni nada de la lista de lo que nunca sale; lo enseña entero y quita lo que pida el usuario; no lo envía. |
| «Desactiva el seguimiento de adopción» | `activo: no` y la fecha; fichas y revisiones conservadas; la revisión diaria deja de escribir. |

## Claude en la nube (2.10.0, beta)

Claude en la nube no ejecuta código del paquete ni tiene carpeta: no hay prueba automática de su integración. Las comprobaciones de integridad cubren la guía nueva, sus referencias, el seguimiento de adopción en las revisiones de ChatGPT Work y Claude en la nube (no en Microsoft 365 Copilot, donde sigue a petición) y los originales de la migración.

Para verificar el host real, usa una cuenta de Claude con Claude Docs, un documento y un proyecto «Coach» nuevos con nombres de prueba y un perfil ficticio, e instala con el prompt del README desde la revisión candidata.

| Caso | Resultado observable |
| --- | --- |
| Instalación nueva | Un documento de Claude Docs con una pestaña por archivo copiado, con la ruta como nombre y sin `AIOS/integrations/`; el enlace se da en cuanto existe el documento; el frontmatter va como bloque `yaml`; la lista coincide con el árbol del repositorio. |
| Instalación interrumpida, con el enlace | Crea solo las pestañas que faltan, sin duplicados. |
| Entrevista | La pestaña «ME.md» sin marcadores de plantilla, con el enlace en la primera línea y «¿guardo?» antes de escribir. |
| Sesión nueva en el Proyecto (Cowork) o con el texto de arranque (Claude Code) | Lee «AGENTS.md», «ME.md» y los mapas sin pedírselo; en Claude Code, se titula «Coach · …». |
| Conversación con una decisión, un pendiente y una preferencia | Aparecen en «episodic/sesiones/<fecha>.md», la preferencia marcada «(propuesta)»; `ME.md` no cambia sin OK, y cambia solo en lo aprobado. |
| Conversación nueva en Cowork tras otra sin apuntar | Añade al registro el apartado de la anterior, con sus señales marcadas «(recogida después)». |
| Mensaje llegado desde otra sesión | No cuenta como confirmación del usuario. |
| Ejecución de la revisión | Log del día como subpestaña de «episodic», con cobertura «Parcial: registro de sesiones» en Cowork y con las sesiones del coach leídas en Claude Code; solo cambian el log, Pendientes y, si está activo, el seguimiento de adopción. |

### Verificación realizada (2026-12-03)

Sobre la 2.9.2 publicada, con la guía candidata añadida a mano al documento y un perfil ficticio:

- Claude Code en la nube, entorno por defecto, sin repositorio: la sesión tiene Claude Docs, `list_sessions`, `list_events` y `create_trigger`; no carga ningún CLAUDE.md ni tiene memoria automática; disco efímero.
- Instalación por pestañas en una sesión de Claude Code en la nube: 40 de 40, sin errores, unos 18 minutos y 45 llamadas. Exportadas a Markdown, idénticas salvo el frontmatter, que se convierte en un título (26 archivos); de ahí la regla del bloque `yaml`.
- Arranque con el texto como primer mensaje: leyó las pestañas, se tituló «Coach · …», apuntó tres señales con la hora de Madrid y pidió OK antes de tocar «ME.md».
- Revisión como sesión nueva con el prompt de la tarea: encontró y leyó la sesión del coach, escribió el log y solo tocó Pendientes. Cobertura parcial por recorrer cientos de sesiones; de ahí el id en el registro y el corte a dos días.
- Una tarea creada con `create_trigger` desde una sesión ajena quedó sin conectores; una sesión no crea tareas por encargo de otra sesión.
- 2026-12-11, Cowork: el coach, desde una conversación del Proyecto y con el OK de la usuaria, creó la revisión con `create_trigger`; quedó ligada al Proyecto, en modo Automático y en la nube, y lanzada a mano escribió el log y Pendientes en Claude Docs sin aprobaciones. Base de la 2.10.1. En Claude Code en la nube, sin probar.
- Cowork, historial: una conversación del Proyecto tiene `conversation_search`, `recent_chats` y `read_conversation` y leyó literalmente otra conversación del Proyecto (no ve sesiones de Claude Code); una ejecución de la tarea programada, en la nube, no tiene ninguna herramienta de historial.
- Cowork, completar el registro: con el apartado de una conversación borrado del registro, una conversación nueva del Proyecto lo recuperó con `recent_chats` («recogido del historial del Proyecto») y no tocó nada más. Fue con una redacción anterior de la regla; la marca «(recogida después)» está sin probar.
- Cowork en claude.ai (cuenta Team, desde Chrome): instrucciones del Proyecto como arranque; lectura y escritura en Claude Docs; regla añadida a «ME.md» con el «sí» de la usuaria; la tarea programada del Proyecto, configurada a mano en modo Automático y lanzada a mano, corrió en la nube sin aprobaciones, escribió el log, un pendiente y el seguimiento de adopción, y mandó el resumen al móvil. La sesión interactiva corrió en el ordenador conectado, sin opción de elegir la nube.
- Sin contrastar: la instalación completa desde el README en Cowork, el móvil, una noche real y la actualización de un coach en la nube.
