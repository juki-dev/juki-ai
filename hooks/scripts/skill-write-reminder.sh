#!/usr/bin/env bash
set -euo pipefail

input="$(cat)"
file_path="$(echo "$input" | jq -r '.tool_input.file_path // empty' 2>/dev/null || true)"

case "$file_path" in
  */.claude/skills/*/SKILL.md)
    echo "Skill generado/actualizado por hr-skill-builder: $file_path. Revisa el frontmatter (name/description) y el contenido antes de hacer commit."
    ;;
esac

exit 0
