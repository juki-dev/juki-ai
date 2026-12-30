# Software Factory

Agentes que llevan una idea desde una especificación vaga hasta software entregado. Cada estación recibe un documento, hace su trabajo y entrega otro documento a la siguiente.

| # | Estación | Recibe | Entrega |
| --- | --- | --- | --- |
| 1 | [Analista de requerimientos](skills/analista-requerimientos/SKILL.md) | Spec vaga (chat, Notion o issues de GitHub o GitLab) | Requerimientos técnicos con brief visual en Mermaid |
| 2 | [Líder técnico](skills/lider-tecnico/SKILL.md) | Requerimientos técnicos | Arquitectura simple y, si hay interfaz, un encargo de diseño |
| 2b | [Diseñador de interfaz](skills/disenador-ui/SKILL.md) | Encargo de diseño | Entrega de diseño (Figma, Claude Design o borrador de texto) que vuelve al líder técnico |
| 3 | [Generador del equipo](skills/generador-equipo/SKILL.md) | Arquitectura lista | `CLAUDE.md`, skills y agentes del proyecto |

Después de la estación 3, el producto lo construyen los agentes que generó la factory (implementador, revisor y qa), con PR que revisa una persona. La skill [fabrica](skills/fabrica/SKILL.md) encadena las cuatro estaciones.

## Instalar

```text
/plugin marketplace add juki-dev/juki-ai
/plugin install software-factory@juki-ai
```

## Analista de requerimientos

Lee la spec, muestra qué está claro, qué es ambiguo y qué falta, y hace las preguntas críticas en rondas de máximo cinco, cada una con su porqué y un valor por defecto. Lo que no se sabe queda como supuesto explícito. Al terminar las preguntas, entrega un brief visual con dos diagramas Mermaid (el mapa del proyecto y su flujo principal) para que confirmes cómo lo entendió, y los ajusta si corriges algo. Entrega un documento con [esta estructura](skills/analista-requerimientos/plantilla-requerimientos.md) y lo guarda en Notion, como comentario del issue o como archivo del repositorio si lo confirmas.

Como entrada acepta texto en el chat, una página de Notion o issues de GitHub o GitLab (uno solo, o varios de un milestone o una épica). Para leer issues usa el conector de GitHub o GitLab, o las CLI `gh` y `glab` autenticadas.

```text
/software-factory:analista-requerimientos <texto, enlace de Notion o issue>
```

```text
Convierte en requerimientos la spec de Notion "App de reservas"
Analiza los issues del milestone "MVP" de mi-org/mi-repo
```

No elige tecnologías ni estima: eso le queda al líder técnico.

## Líder técnico

Lee el documento de requerimientos y su brief visual, revisa el código si ya existe, pregunta solo lo que cambia la arquitectura y entrega un documento con [esta estructura](skills/lider-tecnico/plantilla-arquitectura.md): componentes, decisiones con sus alternativas, modelo de datos y flujo principal en Mermaid, cómo se cumplen los no funcionales, orden de construcción y las competencias que necesitará el equipo de agentes. Busca siempre la arquitectura más simple que cumpla los requerimientos.

Si el proyecto necesita cambios de interfaz, deja la arquitectura **Pendiente de diseño**, termina todo lo que no depende de las pantallas y escribe un encargo de diseño (qué pantallas, para qué, con qué estados y datos, y qué necesita de vuelta). Cuando vuelve el diseño, retoma la arquitectura y la cierra.

```text
/software-factory:lider-tecnico <enlace o ruta del documento de requerimientos>
```

## Diseñador de interfaz

Toma el encargo de diseño y devuelve una [entrega de diseño](skills/disenador-ui/plantilla-entrega-diseno.md) con las pantallas, la navegación, los estados y el impacto en la arquitectura. Trabaja de tres formas:

- **Figma**, con su servidor MCP: lee el sistema de diseño del archivo, diseña un frame por pantalla y estado, verifica con capturas y guarda una versión al aprobar.
- **Claude Design**: prepara el encargo para pegar en Claude Design y lee lo que exportas (enlace, HTML, carpeta o paquete para Claude Code).
- **Texto**: un borrador con la estructura de cada pantalla y la navegación en Mermaid, cuando no hay ninguna herramienta de diseño.

Antes de escribir en Figma o Claude Design pide confirmación. El modo Figma se probó con una cuenta real el 2026-12-29 con el piloto de la factory (archivo nuevo, variables, componentes base y 40 frames); el de Claude Design aún no se ha probado.

```text
/software-factory:disenador-ui <enlace al documento de arquitectura>
```

## Generador del equipo

Lee la arquitectura y deja el repositorio del proyecto listo para que lo construyan agentes: un `CLAUDE.md` corto con el stack, las decisiones, los comandos y cómo se trabaja; una skill por cada competencia que pidió la arquitectura en `.claude/skills/`; y un equipo mínimo de agentes en `.claude/agents/` (implementador, revisor y qa, más especialistas solo si la arquitectura los justifica). Copia los documentos de la factory a `docs/` para que los enlaces sigan valiendo en el repositorio y, si trabajas por issues, puede dejar un borrador de issue por incremento sin publicarlo. Muestra el plan antes de escribir, no inventa comandos (los marca `TODO: confirmar`) y no hace commit sin que lo pidas.

```text
/software-factory:generador-equipo <enlace o ruta del documento de arquitectura>
```

## De punta a punta

```text
/software-factory:fabrica <idea, enlace de Notion, issue o milestone>
```

Lleva la entrada por las cuatro estaciones, guarda dónde quedó cada documento y para entre una y otra para tu visto bueno. Si ya hay documentos de un recorrido anterior, retoma desde donde quedó. Si le dices que decida por ti entre estaciones, corre todo seguido y al final te muestra lo que te habría preguntado.

## Skills y agentes

Cada estación vive en una **skill**, que es la que se usa en conversación y funciona en Claude Code y en claude.ai. Las estaciones 2, 2b y 3 tienen además un **agente** del mismo nombre (`@agent-software-factory:lider-tecnico`, `@agent-software-factory:disenador-ui`, `@agent-software-factory:generador-equipo`) que carga esa skill y la corre en un contexto aislado y sin preguntas, para cuando la orquestación las encadena en modo sin preguntas. La estación 1 no tiene agente: su valor está en conversar contigo.
