---
name: fabrica
description: "Orquesta la software factory de punta a punta: lleva una idea, una spec o issues de GitHub o GitLab por el analista de requerimientos, el líder técnico, el diseñador de interfaz cuando hace falta y el generador del equipo, con una parada para el visto bueno del usuario entre estación y estación."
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
  lider -- "arquitectura lista" --> generador["3. Generador del equipo"]
  generador --> equipo["CLAUDE.md, skills y agentes del proyecto"]
```

## Estado de la línea

Lleva esta tabla en la conversación y muéstrala en cada parada:

| Estación | Documento | Dónde quedó | Estado |
| --- | --- | --- | --- |
| 1. Analista | Requerimientos técnicos | | |
| 2. Líder técnico | Arquitectura | | |
| 2b. Diseñador | Diseño ED-<n> | | No aplica / Abierto / Aprobado |
| 3. Generador | CLAUDE.md, skills y agentes | | |

Antes de empezar, busca si ya hay documentos de un recorrido anterior para este proyecto (Notion, `docs/` del repositorio o comentarios del issue). Si los hay, muestra la tabla y retoma desde la primera estación que no esté terminada, sin rehacer lo anterior.

## Recorrido

1. **Analista de requerimientos.** Usa la skill `software-factory:analista-requerimientos` con la entrada. Es conversación pura con el usuario (preguntas, brief en Mermaid, confirmación), así que corre aquí mismo. Parada: el documento de requerimientos guardado y su estado.
2. **Líder técnico.** Usa la skill `software-factory:lider-tecnico` con el documento de requerimientos. Parada: la arquitectura guardada y su estado.
3. **Diseñador de interfaz**, solo si la arquitectura quedó **Pendiente de diseño**. Usa la skill `software-factory:disenador-ui` con el encargo ED. Parada: la entrega de diseño aprobada. Luego vuelve al líder técnico (su paso 9) para cerrar la arquitectura, y repite si aparece otro encargo.
4. **Generador del equipo**, cuando la arquitectura esté **Lista para construcción**. Usa la skill `software-factory:generador-equipo`. Parada: los archivos creados y los `TODO: confirmar`.

En cada parada, muestra la tabla de estado, lo más importante que salió de la estación (preguntas abiertas, supuestos de riesgo, encargo de diseño) y pregunta si sigue a la siguiente. Si el usuario corrige algo, vuelve a la estación que corresponde antes de avanzar.

## Modo sin preguntas

Si el usuario lo pide, las estaciones 2, 2b y 3 pueden correr con sus agentes (`software-factory:lider-tecnico`, `software-factory:disenador-ui` y `software-factory:generador-equipo`) para no llenar esta conversación. Pásales la ruta o el contenido del documento de entrada y, al generador, la ruta de destino. Esos agentes aplican valores por defecto en vez de preguntar, así que revisa sus supuestos con el usuario en cada parada. La estación 1 siempre corre en conversación, porque su valor está en las preguntas.

## Modo con visto bueno delegado

Si el usuario dice que tú decides entre estación y estación (por ejemplo, para probar la línea de punta a punta), corre las estaciones seguidas en esta conversación sin parar a pedir el sí:

- Cada skill sigue su método y aplica su regla de visto bueno delegado: decide con tu mejor criterio y anota lo que le habrías preguntado.
- Sí paras si aparece una decisión de producto nueva que ningún documento responde, o un paso que no se puede deshacer o que llega a otras personas (publicar, abrir un PR, compartir un archivo).
- En Figma, con la decisión delegada, solo se crea un archivo nuevo en los borradores del usuario.
- Al final, muestra la tabla de estado y una sección **Lo que habría preguntado**, estación por estación.

**Contexto.** Correr todo en una sola conversación consume mucho contexto, sobre todo el diseño en Figma (sus skills son largas y cada tanda de pantallas pesa). El agente `software-factory:disenador-ui` solo lee en Figma y entrega un borrador de texto, así que para diseñar de verdad la estación 2b corre en la conversación; las estaciones 2 y 3 sí pueden ir con sus agentes.

## Al terminar

Muestra la tabla final, los `TODO: confirmar` del generador y el siguiente paso: pedirle al agente `implementador` del proyecto el primer incremento del orden de construcción.
