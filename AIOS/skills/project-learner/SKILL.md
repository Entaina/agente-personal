---
name: project-learner
description: >-
  Lee el log del día y detecta movimiento del frente de ejecución — proyectos
  nuevos que asoman en las conversaciones, áreas de responsabilidad sin
  archivo, avances y decisiones de los existentes, estados que ya no cuadran
  con la realidad, y una estructura que ya no encaja con el trabajo. Todo lo
  convierte en propuestas (crear, actualizar, cambiar estado, reajustar) que
  esperan la firma del usuario; las aprobadas se aplican vía
  project-manager. No aplica nada por su cuenta. Corre cada noche en la tarea
  programada del Sistema Proyectos y Áreas, tras la nocturna del Learning
  System. Se activa con frases como: "propuestas de proyectos", "qué proyectos
  has detectado", "project learner".
metadata:
  system: proyectos-y-areas
  status: active
  created: "2026-06-11"
  updated: "2026-12-11"
---
# project-learner

Detecta el movimiento de la cartera en el registro del día. Propone; quien escribe es project-manager, con firma.

## Cuándo usarla

- Cada noche, en la tarea programada del Sistema Proyectos y Áreas (tras la nocturna del Learning System, porque lee su log).
- A demanda, si el usuario quiere saber qué movimiento de proyectos dio el día.

## Cuándo NO usarla

- Para gestionar proyectos en vivo durante una conversación: eso es project-manager.
- Para auditar forma, registro o ciclo de vida: eso es project-janitor.
- Para señales que no van de proyectos (hechos, preferencias): eso es el Learning System.

## Workflow

1. Si el log de hoy no existe, ejecuta episodic-learner primero. El log es la única fuente.
2. Lee el log completo y los archivos de `projects/` y `areas/`. Busca cinco cosas:
   - **Proyecto nuevo**: algo con objetivo y trabajo real detrás que asoma en el día y no tiene archivo. → Propuesta de creación desde `AIOS/Templates/project-template.md`, con el status que corresponda (`pending` o `working`).
   - **Área que asoma**: una responsabilidad recurrente sin archivo — algo que el usuario atiende una y otra vez y que no puede "acabarse". → Propuesta de creación desde `AIOS/Templates/area-template.md`, con un borrador de su Estándar.
   - **Avance de existente**: decisión tomada, paso completado, persona nueva, cambio de rumbo o de estándar que toca a un proyecto o área con archivo. → Propuesta de actualización (qué sección, qué texto).
   - **Estado que miente**: el log demuestra que un `pending` ya está en marcha, que un `working` se dio por cerrado, o que un área `active` se traspasó. → Propuesta de cambio de status, explícita.
   - **Reajuste de la estructura**: la forma de la cartera ya no encaja con el trabajo. Solo con una de estas señales, comprobable en los archivos o en el log: un área (o subárea) con más de cinco proyectos abiertos (`pending` o `working`); tres o más proyectos sin área que empujan lo mismo, o un proyecto sin área cuyo trabajo de hoy encaja en un área que ya existe; dos áreas cuyo estándar y proyectos se solapan; un proyecto o área en un solo archivo para el que hoy se produjo material propio (un borrador, un entregable, notas). → Propuesta de reajuste con el cambio concreto (crear subárea, mover un proyecto a un área, fusionar dos áreas, pasar a carpeta) y la señal que la justifica. Una sola por noche, la de más señal; la reorganización entera se hace con project-manager, a demanda.
3. Antes de redactar, consulta `AIOS/propuestas-descartadas.md`: una entrada equivalente por proyecto (o área) y cambio bloquea la propuesta, salvo evidencia nueva relevante; si la hay, cita la entrada y explica qué cambió.
4. Redacta cada propuesta en el bloque `## Propuestas` del log, tipo `proyectos`, con la plantilla: destino, cambio concreto listo para aplicar, fuente, estado `pendiente`.
5. No crees ni modifiques nada en `projects/`. Tu output son propuestas; las aprobadas se aplican vía project-manager.

## Qué produce

Propuestas de proyectos al pie del log, listas para la firma del usuario.

## Reglas

- Aplica el test PARA antes de proponer: ¿puede acabarse? → proyecto; ¿es responsabilidad continua con estándar? → área; ¿cabe en un Pendiente de ME.md? → no es ninguna de las dos. No infles la cartera.
- Una propuesta = un proyecto y un cambio. El cambio, redactado listo para aplicar.
- Los cambios de estado siempre como propuesta explícita, nunca implícitos dentro de otra.
- Un reajuste nunca va por intuición: sin una de las señales de la lista, no se propone. No propongas reorganizar porque sí.
- Sin movimiento, sin propuestas. Cero es un resultado válido.
- Usa las palabras del usuario cuando existan en el log.

## Casos límite

- **El mismo proyecto asoma varios días sin que el usuario apruebe crearlo**: re-presenta la propuesta (sigue `pendiente`), no la dupliques.
- **Movimiento ambiguo** (¿es proyecto o tarea suelta?): propónlo como pregunta, con la regla del Pendiente a la vista, y que decida el usuario.
- **Día con mucho movimiento**: tope de 5 propuestas, las de más señal. El reajuste cuenta dentro del tope.
- **El reajuste sigue pendiente días después**: re-presenta la misma propuesta, no generes otra sobre la misma estructura con la misma señal.
