---
name: generate-project-skills
description: Ejecuta solo la tercera etapa del pipeline -- invoca al subagente hr-skill-builder, que lee la sección de competencias técnicas de docs/requirements/technical-analysis.md y crea/actualiza los skills del proyecto en .claude/skills/.
disable-model-invocation: true
---

Invoca al subagente `hr-skill-builder`. Argumentos adicionales del usuario, si los hay: $ARGUMENTS

Si `docs/requirements/technical-analysis.md` no existe todavía, avisa al usuario y sugiere ejecutar primero `/project-analysis-agents:technical-analysis`.

Al terminar, muestra la tabla resumen que devuelva el agente (competencia → skill creado/actualizado → ruta).
