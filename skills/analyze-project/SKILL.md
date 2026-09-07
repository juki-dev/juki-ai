---
name: analyze-project
description: Ejecuta el pipeline completo de análisis de proyecto sobre la descripción dada en $ARGUMENTS -- requirements-analyst, luego technical-analyst, luego hr-skill-builder -- generando docs/requirements/requirements-analysis.md, docs/requirements/technical-analysis.md y las skills del proyecto en .claude/skills/.
disable-model-invocation: true
---

# Pipeline de análisis de proyecto

Descripción del proyecto/feature a analizar: $ARGUMENTS

Ejecuta el pipeline completo, un paso a la vez, esperando a que cada uno termine antes de continuar:

1. Invoca al subagente `requirements-analyst` con la descripción anterior como entrada. Debe producir/actualizar `docs/requirements/requirements-analysis.md`.
2. Invoca al subagente `technical-analyst`. Debe leer el documento del paso 1 y producir/actualizar `docs/requirements/technical-analysis.md`, incluyendo la sección "Competencias técnicas requeridas".
3. Invoca al subagente `hr-skill-builder`. Debe leer la sección de competencias del paso 2 y crear/actualizar los skills correspondientes en `.claude/skills/`.

Si algún paso reporta preguntas abiertas críticas o bloqueantes, pausa el pipeline en ese punto y pregúntale al usuario antes de continuar con el siguiente agente, en lugar de asumir respuestas.

Al final, resume para el usuario: rutas de los documentos generados, y la tabla de competencias → skills creados/actualizados que devolvió `hr-skill-builder`.
