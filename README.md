# juki-ai — Project Analysis Agents

Plugin de Claude Code que implementa un pipeline de tres agentes para analizar proyectos de principio a fin:

1. **`requirements-analyst`** — levanta y estructura los requerimientos funcionales/no funcionales, historias de usuario y preguntas abiertas.
2. **`technical-analyst`** — a partir de los requerimientos, define arquitectura, stack, modelo de datos, riesgos y, sobre todo, las **competencias técnicas** que el proyecto va a necesitar.
3. **`hr-skill-builder`** — actúa como "RRHH" del pipeline: por cada competencia técnica identificada, crea o actualiza un Claude Code Skill (`SKILL.md`) en `.claude/skills/` del proyecto destino, para que futuros agentes ya sepan ejecutar esa competencia.

## Estructura del plugin

```
.claude-plugin/plugin.json        # manifest del plugin
agents/
  requirements-analyst.md
  technical-analyst.md
  hr-skill-builder.md
skills/
  analyze-project/SKILL.md            # /project-analysis-agents:analyze-project — corre el pipeline completo
  analyze-requirements/SKILL.md       # /project-analysis-agents:analyze-requirements — solo etapa 1
  technical-analysis/SKILL.md         # /project-analysis-agents:technical-analysis — solo etapa 2
  generate-project-skills/SKILL.md    # /project-analysis-agents:generate-project-skills — solo etapa 3
hooks/
  hooks.json
  scripts/
    pipeline-status.sh   # SessionStart: recuerda en qué etapa del pipeline va el proyecto
    skill-write-reminder.sh  # PostToolUse: avisa cuando se crea/edita un skill generado por hr-skill-builder
```

## Uso

Cargar el plugin localmente para probarlo:

```
claude --plugin-dir .
```

Correr el pipeline completo sobre un proyecto o feature:

```
/project-analysis-agents:analyze-project <descripción del proyecto o feature>
```

Esto genera, en el proyecto donde se ejecuta:

- `docs/requirements/requirements-analysis.md`
- `docs/requirements/technical-analysis.md`
- Skills nuevos/actualizados en `.claude/skills/<competencia>/SKILL.md`

También se puede correr cada etapa por separado con `/project-analysis-agents:analyze-requirements`, `/project-analysis-agents:technical-analysis` y `/project-analysis-agents:generate-project-skills`.

## Estado

Andamiaje inicial del plugin. Próximos pasos sugeridos: probar el pipeline end-to-end contra un proyecto real, y ajustar los prompts de los agentes según los resultados.
