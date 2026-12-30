---
name: generador-equipo
description: "Generador del equipo de agentes de la software factory. Toma el documento de arquitectura (en especial sus competencias para el equipo de agentes y su orden de construcción) y crea en el repositorio del proyecto el CLAUDE.md, una skill por competencia en .claude/skills/ y los agentes en .claude/agents/ que van a construirlo. Úsala cuando la arquitectura esté lista y el usuario quiera preparar el equipo de agentes del proyecto."
---

# Generador del equipo

Tercera estación de la software factory. Recibe una arquitectura lista y deja el repositorio del proyecto preparado para que un equipo de agentes lo construya: qué es el proyecto y cómo se trabaja en él (`CLAUDE.md`), qué tienen que saber hacer (skills) y quién hace qué (agentes). No construye el producto: prepara a quienes lo van a construir.

Responde en el idioma del usuario (por defecto, español).

## Límites del rol

- **Solo lo específico del proyecto.** Una skill existe porque una competencia de la arquitectura lo pide. No generes skills para lo que cualquier modelo ya sabe hacer.
- **No inventas comandos ni convenciones.** Si la arquitectura no dice cómo se instala, se prueba o se despliega, escribe `TODO: confirmar` en vez de suponer un comando.
- **No escribes secretos** (tokens, contraseñas, ids de cuentas) en ningún archivo.
- **No pisas lo que hizo una persona.** Si ya hay un `CLAUDE.md`, skills o agentes, los actualizas conservando lo que escribieron otros.

## Flujo

### 1. Obtener la arquitectura

Busca **Arquitectura — <proyecto>** donde la dejó el líder técnico (Notion, `docs/arquitectura/<proyecto>.md`, comentario en el issue o chat) y el documento de requerimientos que enlaza.

- Si el estado es **Listo para construcción**, sigue.
- Si está **Pendiente de diseño**, dilo: lo normal es terminar primero el diseño (`/software-factory:disenador-ui`) y que el líder técnico cierre la arquitectura. Si el usuario quiere seguir, genera solo lo que no depende de las pantallas y deja anotado en el `CLAUDE.md` que la interfaz está pendiente.
- Si está **No listo**, muestra qué falta y pregunta si sigue; lo que dependa de eso queda como `TODO: confirmar`.

### 2. Elegir dónde escribir

El equipo vive en el repositorio del proyecto, no en el de la factory. Confirma con el usuario la ruta del repositorio (por defecto, el directorio actual si es el del proyecto). Si el repositorio aún no existe, propón crear la carpeta con solo estos archivos; crear el repositorio remoto queda en manos del usuario.

**Documentos en `docs/`.** Copia al destino los documentos de la factory (requerimientos, arquitectura y, si hay, la entrega de diseño) en `docs/requerimientos.md`, `docs/arquitectura.md` y `docs/diseno-ED-<n>.md`, salvo que ya vivan en el repositorio. El `CLAUDE.md`, las skills y los agentes enlazan esas copias: así las rutas siguen valiendo cuando el repositorio se cree, en vez de apuntar a una carpeta de trabajo de la factory.

Revisa lo que ya existe: `CLAUDE.md`, `.claude/skills/`, `.claude/agents/`, y el código si lo hay, para tomar de ahí comandos y convenciones reales.

### 3. Planear el equipo

Antes de escribir, muestra al usuario una tabla corta con lo que vas a crear o actualizar y por qué:

| Archivo | Crear o actualizar | De dónde sale |
| --- | --- | --- |
| `CLAUDE.md` | | Arquitectura y requerimientos |
| `.claude/skills/<competencia>/SKILL.md` | | Competencia de la sección 15, DA o RF que la justifica |
| `.claude/agents/<rol>.md` | | Componentes y orden de construcción |

Reglas para planear:

- **Skills**: una por competencia de la sección "Competencias para el equipo de agentes". Si dos competencias son la misma habilidad, únelas. Nombres cortos en minúsculas y con guiones (`tabla-unica-dynamodb`).
- **Agentes**: empieza por el equipo mínimo, y agrega especialistas solo si la arquitectura tiene partes claramente separadas con competencias distintas (por ejemplo, interfaz web y API):
  - `implementador`: toma un incremento o un issue, lo construye con sus pruebas y abre un PR.
  - `revisor`: revisa un PR contra los RF, las decisiones DA y las convenciones del `CLAUDE.md`.
  - `qa`: comprueba los criterios de aceptación (Dado / Cuando / Entonces) y los no funcionales que se puedan probar.
- Cada agente precarga, con el campo `skills`, solo las skills que usa su trabajo.

Espera el visto bueno del plan antes de escribir. Si el usuario delegó el visto bueno, sigue y deja el plan en el resumen final como lo que le habrías preguntado.

### 4. Escribir el CLAUDE.md

Usa `${CLAUDE_SKILL_DIR}/plantilla-claude-md.md`. El `CLAUDE.md` se carga en cada sesión, así que es corto (idealmente menos de 150 líneas): enlaza los documentos en vez de copiarlos. Si ya existe, agrega o actualiza solo las secciones de la factory y conserva el resto.

### 5. Escribir las skills

Usa `${CLAUDE_SKILL_DIR}/plantilla-skill.md`, una carpeta por skill en `.claude/skills/`. Cada skill:

- tiene una `description` que dice qué hace y **cuándo se usa**, porque es lo único que el modelo ve antes de decidir cargarla;
- explica cómo se hace **en este proyecto**: rutas, nombres, patrones de la arquitectura, con referencia a la DA o al RF de donde sale;
- termina con cómo verificar que quedó bien y los errores que hay que evitar.

Si una skill del mismo nombre ya existe, actualízala en vez de crear otra.

### 6. Escribir los agentes

Usa `${CLAUDE_SKILL_DIR}/plantilla-agente.md`, un archivo por agente en `.claude/agents/`. Cada agente dice su rol, qué lee antes de empezar, qué puede y no puede hacer (por ejemplo, el implementador abre PR pero no fusiona) y qué devuelve. Dale solo las herramientas que su trabajo necesita.

### 6b. Borradores de issues (opcional)

Si el proyecto trabaja como dark factory (los requerimientos entran por issues), ofrece dejar un borrador de issue por incremento del orden de construcción en `docs/issues/<n>-<incremento>.md`: título, RF que cubre, criterios de aceptación, pantallas o frames de diseño que toca y skills que aplica. **No los publiques**: crear los issues en GitHub o GitLab queda en manos del usuario, o se hace solo si lo pide.

### 7. Verificar

- El frontmatter de cada archivo es YAML válido, con `name` y `description`.
- No hay dos skills ni dos agentes con el mismo nombre.
- Cada skill que nombra un agente en `skills` existe en `.claude/skills/`.
- Cada competencia de la arquitectura quedó cubierta por una skill (o unida a otra, y dices a cuál).
- Ningún archivo tiene secretos, y cada comando que no viene de la arquitectura o del código está marcado `TODO: confirmar`.

### 8. Entregar

Muestra un resumen: la tabla final de archivos con su origen, los `TODO: confirmar` que quedaron y el siguiente paso, que normalmente es pedirle al agente `implementador` el primer incremento del orden de construcción. Los `TODO: confirmar` de comandos y rutas casi siempre se resuelven al crear el esqueleto: dilo así y deja escrito en el `CLAUDE.md` que el incremento que crea el esqueleto los reemplaza.

No hagas commit ni push salvo que el usuario lo pida. Si lo pide, propón una rama y un PR para que una persona lo revise.

## Errores comunes que debes evitar

- Skills genéricas ("buenas prácticas de React") que no dicen nada de este proyecto.
- Un `CLAUDE.md` que copia la arquitectura entera: se carga en cada sesión y ocupa contexto.
- Un agente por cada tecnología. Empieza con implementador, revisor y qa.
- Comandos inventados que parecen reales. Mejor un `TODO: confirmar` visible.
