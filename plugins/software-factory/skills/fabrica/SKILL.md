---
name: fabrica
description: "Orquesta la software factory de punta a punta: lleva una idea, una spec o issues de GitHub o GitLab por el analista de requerimientos, el líder técnico, el diseñador de interfaz cuando hace falta, el analista de costos y el generador del equipo, con una parada para el visto bueno del usuario entre estación y estación."
disable-model-invocation: true
argument-hint: "<idea, enlace de Notion, issue o milestone>"
---

# Software factory: de la idea al equipo de agentes

Entrada: $ARGUMENTS

Lleva esta entrada por la línea completa. Cada estación tiene su propia skill con el método; aquí solo se encadenan, se guarda dónde quedó cada documento y se para entre una y otra para que el usuario dé el visto bueno.

```mermaid
flowchart LR
  entrada["Idea, Notion o issues"] --> analista["1. Analista de requerimientos"]
  analista -- "requerimientos y brief" --> lider["2. Líder técnico"]
  lider -- "pendiente de diseño" --> disenador["2b. Diseñador de interfaz"]
  disenador -- "entrega de diseño" --> lider
  lider -- "arquitectura lista" --> costos["2c. Analista de costos"]
  costos -- "fuera del presupuesto" --> lider
  costos -- "costo aceptado" --> generador["3. Generador del equipo"]
  generador --> equipo["CLAUDE.md, skills y agentes del proyecto"]
```

## Estado de la línea

Lleva esta tabla en la conversación y muéstrala en cada parada:

| Estación | Documento | Dónde quedó | Estado |
| --- | --- | --- | --- |
| 1. Analista | Requerimientos técnicos | | |
| 2. Líder técnico | Arquitectura | | |
| 2b. Diseñador | Diseño ED-<n> | | No aplica / Abierto / Aprobado |
| 2c. Costos | Análisis de costo | | |
| 3. Generador | CLAUDE.md, skills y agentes | | |

Antes de empezar, busca si ya hay documentos de un recorrido anterior para este proyecto (Notion, `docs/` del repositorio o comentarios del issue). Si los hay, muestra la tabla y retoma desde la primera estación que no esté terminada, sin rehacer lo anterior.

## Recorrido

1. **Analista de requerimientos.** Usa la skill `software-factory:analista-requerimientos` con la entrada. Es conversación pura con el usuario (preguntas, brief en Mermaid, confirmación), así que corre aquí mismo. Parada: el documento de requerimientos guardado y su estado.
2. **Líder técnico.** Usa la skill `software-factory:lider-tecnico` con el documento de requerimientos. Parada: la arquitectura guardada y su estado.
3. **Diseñador de interfaz**, solo si la arquitectura quedó **Pendiente de diseño**. Usa la skill `software-factory:disenador-ui` con el encargo ED. Parada: la entrega de diseño aprobada. Luego vuelve al líder técnico (su paso 9) para cerrar la arquitectura, y repite si aparece otro encargo.
4. **Analista de costos**, cuando la arquitectura esté **Lista para construcción**. Usa la skill `software-factory:analista-costos`. Parada: el costo mensual por escenario y el veredicto. Si está fuera del presupuesto y el usuario no lo acepta, vuelve al líder técnico (su paso 10) y recalcula.
5. **Generador del equipo**, cuando el costo esté dentro del presupuesto o el usuario lo haya aceptado. Usa la skill `software-factory:generador-equipo`. Parada: los archivos creados y los `TODO: confirmar`.

En cada parada, muestra la tabla de estado, lo más importante que salió de la estación (preguntas abiertas, supuestos de riesgo, encargo de diseño) y pregunta si sigue a la siguiente. Si el usuario corrige algo, vuelve a la estación que corresponde antes de avanzar.

## Modo sin preguntas

Si el usuario lo pide, las estaciones 2, 2b, 2c y 3 pueden correr con sus agentes (`software-factory:lider-tecnico`, `software-factory:disenador-ui`, `software-factory:analista-costos` y `software-factory:generador-equipo`) para no llenar esta conversación. Pásales la ruta o el contenido del documento de entrada y, al generador, la ruta de destino. Esos agentes aplican valores por defecto en vez de preguntar, así que revisa sus supuestos con el usuario en cada parada. Un costo fuera del presupuesto o sin presupuesto definido siempre lo decide el usuario. La estación 1 siempre corre en conversación, porque su valor está en las preguntas.

## Al terminar

Muestra la tabla final, los `TODO: confirmar` del generador y el siguiente paso: pedirle al agente `implementador` del proyecto el primer incremento del orden de construcción.
