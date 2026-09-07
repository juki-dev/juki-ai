#!/usr/bin/env bash
set -euo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
REQ="$ROOT/docs/requirements/requirements-analysis.md"
TECH="$ROOT/docs/requirements/technical-analysis.md"
SKILLS_DIR="$ROOT/.claude/skills"

if [ ! -f "$REQ" ]; then
  exit 0
fi

if [ ! -f "$TECH" ]; then
  echo "Pipeline de análisis de proyecto: existe requirements-analysis.md pero falta el análisis técnico. Ejecuta /project-analysis-agents:technical-analysis para continuar."
  exit 0
fi

if [ ! -d "$SKILLS_DIR" ] || [ -z "$(ls -A "$SKILLS_DIR" 2>/dev/null)" ]; then
  echo "Pipeline de análisis de proyecto: existe technical-analysis.md pero todavía no se generaron skills del proyecto. Ejecuta /project-analysis-agents:generate-project-skills para continuar."
fi

exit 0
