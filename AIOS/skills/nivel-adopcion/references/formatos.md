# Formatos del seguimiento de adopción (beta)

Los cuatro archivos de `episodic/adopcion/`. Los escribe solo `nivel-adopcion`. Fechas en la zona horaria del usuario.

```
episodic/adopcion/
  estado.md                  etapa vigente, historial y comentarios del usuario
  diario/AAAA-MM-DD.md       ficha de un día con actividad
  revisiones/AAAA-MM-DD.md   revisión de etapa
  informes/AAAA-MM-DD.md     informe para enviar, solo a demanda
```

## estado.md

```markdown
---
activo: sí | no
activado: de serie | usuario | entrenador
avisado: sí | no
desde: AAAA-MM-DD
etapa: sin lectura | Curiosidad | Exploración | Experimentación | Integración
etapa_desde: AAAA-MM-DD
origen: primera revisión | entrenador | usuario
ultima_revision: AAAA-MM-DD
---
# Seguimiento de adopción

Nota interna del coach, en beta: cómo trabaja el usuario con la IA según sus conversaciones con el coach. Vive en esta carpeta y sale de aquí solo si el usuario la envía.

## Historial

- AAAA-MM-DD · {etapa anterior} → {etapa nueva} · revisiones/AAAA-MM-DD.md

## Comentarios del usuario

- AAAA-MM-DD · {lo que dijo, con sus palabras}
```

## Ficha del día

```markdown
---
fecha: AAAA-MM-DD
cobertura: completa | parcial: {causa} | no disponible: {causa}
---
# Adopción · AAAA-MM-DD

## Uso

- Conversaciones: {n} · Franja: {mañana | tarde | noche} · App: {app}
- Skills y conectores: {nombres} | sin datos

## Zonas del rol

{de la lista cerrada de la rúbrica, separadas por comas}

## Observaciones

- {dimensión} · {avance | fricción} · {frase en genérico} · {conv identificador, turno}

## Hecho operativo

{sí | parcial | no} · {qué tipo de cosa, en genérico: un informe recurrente, una skill guardada…}
```

Entre cero y siete observaciones, las que más dicen del día. Cero es válido.

## Revisión

```markdown
---
fecha: AAAA-MM-DD
ventana: AAAA-MM-DD a AAAA-MM-DD
fichas: {n}
cobertura: {completa | parcial: causa}
---
# Revisión de adopción · AAAA-MM-DD

- **Etapa cumplida en la ventana**: {etapa | sin señal suficiente}
- **Etapa vigente**: {etapa} ({sin cambio | sube desde X | baja desde X | primera lectura | señal: cumple X por primera vez})
- **Estado de actividad**: {activo | en riesgo | desenganchándose | inactivo}
- **Estancamiento**: {no | {n} días en la etapa}

## Evidencia

1. {dimensión} · {frase en genérico} · {ficha AAAA-MM-DD; conv identificador, turno}
2. …
3. …

## Qué falta para la siguiente etapa

{una o dos frases, según la evidencia mínima de la rúbrica}

## Qué bloquea

{Actitud | Habilidad | Conocimiento} · {intervención}

## Fricciones

- {en genérico}

## Dudas de lectura

{si alguna regla no encajó; si no, «ninguna»}
```

## Informe para enviar

Se compone desde cero a partir de la última revisión, sin copiar texto de fichas ni revisiones y sin referencias a conversaciones.

```markdown
---
fecha: AAAA-MM-DD
ventana: AAAA-MM-DD a AAAA-MM-DD
---
# Informe de adopción · AAAA-MM-DD

Seguimiento del coach (beta). Mide la etapa con su coach, no todo su uso de la IA.

| Campo | Valor |
| --- | --- |
| Ventana y cobertura | {fechas} · {n} días con actividad · {completa | parcial: causa} |
| Etapa con su coach | {etapa} ({sin cambio | sube desde X | baja desde X}) |
| Estado de actividad | {estado} |
| Qué bloquea | {Actitud | Habilidad | Conocimiento} · {intervención} |
| Zonas del rol | {lista cerrada} |
| Hechos operativos | {n} · {tipos en genérico} |
| Fricciones | {en genérico} |
| Siguiente paso | {uno, en una frase} |

{Una línea por dimensión con algo que decir, en genérico.}
```
