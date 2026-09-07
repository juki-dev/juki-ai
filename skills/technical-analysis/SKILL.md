---
name: technical-analysis
description: Ejecuta solo la segunda etapa del pipeline -- invoca al subagente technical-analyst, que lee docs/requirements/requirements-analysis.md y genera docs/requirements/technical-analysis.md.
disable-model-invocation: true
---

Invoca al subagente `technical-analyst`. Argumentos adicionales del usuario, si los hay: $ARGUMENTS

Si `docs/requirements/requirements-analysis.md` no existe todavía, avisa al usuario y sugiere ejecutar primero `/project-analysis-agents:analyze-requirements`.

Al terminar, muestra el resumen del agente (ruta del documento y competencias técnicas identificadas). Si el usuario quiere continuar, sugiere `/project-analysis-agents:generate-project-skills`.
