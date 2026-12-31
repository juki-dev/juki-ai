# juki-ai

Mi repositorio de trabajo con IA: las skills y los agentes que uso con Claude, empaquetados como plugins de [Claude Code](https://code.claude.com/docs) y versionados con Git.

Soy **Cristian Henao**, ingeniero electrónico y desarrollador de software, con foco en integraciones, procesos ETL y AWS.

## Para qué existe

1. **Centralizar y hacer seguimiento.** Un solo lugar para mis skills y agentes, con historial de cambios: qué modifiqué, cuándo y por qué.
2. **Mostrar cómo trabajo con IA.** Si estás evaluando mi perfil, aquí puedes leer las instrucciones reales que le doy a un agente, no solo una descripción de ellas.

## Cómo trabajo con IA

Estos criterios se pueden verificar en las skills del repositorio:

| Criterio | Cómo se aplica | Dónde verlo |
| --- | --- | --- |
| **Una sola fuente de verdad** | El CV se genera a partir de un único archivo de datos (una página de Notion), que se vuelve a leer en cada ejecución. | [cv-tailor](plugins/juki-personal/skills/cv-tailor/SKILL.md) |
| **No inventar** | La IA puede reordenar y reformular, pero no agregar experiencia ni tecnologías. Lo que falta se reporta como brecha. | [cv-tailor](plugins/juki-personal/skills/cv-tailor/SKILL.md) |
| **Código para lo repetible** | El modelo decide el contenido y un script genera el PDF, así todas las versiones tienen el mismo formato. | [cv_template.py](plugins/juki-personal/skills/cv-tailor/scripts/cv_template.py) |
| **Verificar antes de escribir** | Se lee el esquema actual de la base antes de registrar, y se busca si el registro ya existe para no duplicarlo. | [cv-tailor](plugins/juki-personal/skills/cv-tailor/SKILL.md), [mantenimiento-hogar](plugins/juki-personal/skills/mantenimiento-hogar/SKILL.md) |
| **Preguntar solo lo necesario** | Se pide el dato que falta y se usan valores por defecto para lo opcional. | [mantenimiento-hogar](plugins/juki-personal/skills/mantenimiento-hogar/SKILL.md) |
| **Documentar los fallos** | Cuando una ruta no funciona, la skill dice cuál es y por qué, para no repetir el error. | [cv-tailor](plugins/juki-personal/skills/cv-tailor/SKILL.md) |

## Contenido

### Plugin `juki-personal`

Skills para tareas del día a día.

| Skill | Qué hace | Requiere |
| --- | --- | --- |
| `setup` | Crea y actualiza la configuración personal. | — |
| `cv-tailor` | Adapta mi CV a una vacante, en el idioma de la oferta, genera un PDF compatible con ATS y puede registrar la postulación. | Python con `reportlab`; conector de Notion (y Google Drive para guardar el PDF) |
| `mantenimiento-hogar` | Registra mantenimientos, crea tareas y consulta pendientes y gastos de vehículos, plantas, mascota y hogar. | Conector de Notion |

### Plugin `software-factory`

Agentes que llevan una idea desde una especificación vaga hasta software entregado, una estación a la vez. Detalle en [su README](plugins/software-factory/README.md).

| Skill | Qué hace | Requiere |
| --- | --- | --- |
| `analista-requerimientos` | Convierte una spec vaga en requerimientos técnicos: diagnostica qué falta, hace las preguntas críticas, confirma en Mermaid cómo entendió el proyecto y entrega un documento listo para el líder técnico. | Opcional: conector de Notion, y para leer issues el conector de GitHub o GitLab o las CLI `gh` / `glab` |
| `lider-tecnico` | Convierte los requerimientos en una arquitectura simple con diagramas en Mermaid, decisiones, observabilidad (Sentry por defecto) y orden de construcción. Si hay cambios de interfaz, la deja pendiente y encarga el diseño. | Opcional: los mismos conectores o CLI que el analista |
| `disenador-ui` | Toma el encargo de diseño y diseña las pantallas en Figma, en Claude Design o en un borrador de texto, con su impacto en la arquitectura. | Opcional: servidor MCP de Figma o Claude Design |
| `analista-costos` | Estima el costo mensual de operar la arquitectura en tres escenarios, con precios oficiales, y lo compara con el presupuesto. | Acceso a la web para consultar precios |
| `generador-equipo` | Crea en el repositorio del proyecto el `CLAUDE.md`, una skill por competencia y los agentes que lo van a construir. | — |
| `fabrica` | Encadena las cinco estaciones, con una parada para tu visto bueno entre cada una. | — |

### En construcción

El plugin `juki-dev` reunirá skills, agentes y hooks para trabajo de código: revisión, pruebas y convenciones propias.

## Rutinas programadas

Además de las skills, tengo agentes que corren solos cada día: una búsqueda de vacantes y un resumen de mantenimiento. Están documentados en [routines/](routines/README.md).

## Cómo usar el plugin

Funciona en [Claude Code](https://code.claude.com/docs) y se puede agregar en claude.ai.

### Instalar en claude.ai

En [claude.ai/customize/plugins](https://claude.ai/customize/plugins), elige **Add → Add marketplace**, escribe `juki-dev/juki-ai` e instala **Juki Personal** y/o **Software Factory**.

### Instalar en Claude Code

Dentro de una sesión de Claude Code:

```text
/plugin marketplace add juki-dev/juki-ai
/plugin install juki-personal@juki-ai
/plugin install software-factory@juki-ai
```

Luego ejecuta `/reload-plugins` o reinicia la sesión.

### Probar desde un clon local

```bash
git clone https://github.com/juki-dev/juki-ai.git
cd juki-ai
claude --plugin-dir ./plugins/juki-personal --plugin-dir ./plugins/software-factory
```

### Configurar tus datos

El repositorio no incluye datos personales ni identificadores. Después de instalar, ejecuta:

```text
/juki-personal:setup
```

La skill te pide la información y la guarda en tu Notion, así que funciona igual en Claude Code y en claude.ai y se conserva al actualizar:

| Qué | Dónde |
| --- | --- |
| Datos del CV | Página **About me** ([plantilla](plugins/juki-personal/skills/setup/about-me.template.md)) |
| Mantenimiento del hogar | Página **Hogar** y sus tres bases |

### Invocar las skills

Puedes pedir la tarea en lenguaje natural o llamar la skill por su nombre:

```text
/juki-personal:cv-tailor <texto de la vacante>
/juki-personal:mantenimiento-hogar ¿qué toca esta semana?
/software-factory:analista-requerimientos <spec, enlace de Notion o issue>
/software-factory:lider-tecnico <documento de requerimientos>
/software-factory:fabrica <idea, enlace de Notion o issue>
```

```text
Adapta mi CV a esta oferta: ...
Le cambié el aceite a la moto hoy a los 12.400 km
```

### Actualizar

```text
/plugin marketplace update juki-ai
/plugin update juki-personal@juki-ai
```

## Estructura

```text
juki-ai/
├── .claude-plugin/
│   └── marketplace.json          # Catálogo de plugins
└── plugins/
    ├── juki-personal/
    │   ├── .claude-plugin/
    │   │   └── plugin.json       # Manifiesto y versión del plugin
    │   └── skills/
    │       ├── setup/            # Configuración inicial y plantilla
    │       ├── cv-tailor/        # SKILL.md y script del PDF
    │       └── mantenimiento-hogar/
    └── software-factory/
        ├── .claude-plugin/
        │   └── plugin.json
        ├── README.md             # Estaciones de la fábrica
        ├── agents/               # Agentes delgados que cargan las skills (estaciones 2, 2b, 2c y 3)
        └── skills/
            ├── analista-requerimientos/   # SKILL.md y plantilla del documento
            ├── analista-costos/           # SKILL.md y plantilla de costos
            ├── lider-tecnico/             # SKILL.md y plantilla de arquitectura
            ├── disenador-ui/              # SKILL.md y plantilla de la entrega de diseño
            ├── generador-equipo/          # SKILL.md y plantillas de CLAUDE.md, skill y agente
            └── fabrica/                   # Orquestación de punta a punta
```

## Seguimiento de cambios

Cada cambio queda en el historial de Git. Al publicar una nueva versión de un plugin hay que subir el número `version` en su `plugin.json`; si no, quienes ya lo instalaron no reciben la actualización.

## Licencia

[MIT](LICENSE)
