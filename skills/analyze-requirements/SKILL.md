---
name: analyze-requirements
description: Ejecuta solo la primera etapa del pipeline -- invoca al subagente requirements-analyst sobre la descripción dada en $ARGUMENTS para generar docs/requirements/requirements-analysis.md.
disable-model-invocation: true
---

Invoca al subagente `requirements-analyst` con la siguiente descripción de proyecto/feature como entrada:

$ARGUMENTS

Al terminar, muestra al usuario el resumen que devuelva el agente (ruta del documento y preguntas abiertas). Si el usuario quiere continuar con el análisis técnico, sugiere `/project-analysis-agents:technical-analysis`.
