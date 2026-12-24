# Software Factory

Agentes que llevan una idea desde una especificación vaga hasta software entregado. Cada estación recibe un documento, hace su trabajo y entrega otro documento a la siguiente.

| # | Estación | Recibe | Entrega | Estado |
| --- | --- | --- | --- | --- |
| 1 | [Analista de requerimientos](skills/analista-requerimientos/SKILL.md) | Spec vaga (Notion o chat) | Requerimientos técnicos | Disponible |
| 2 | Líder técnico | Requerimientos técnicos | Diseño técnico y plan de trabajo | Pendiente |
| 3 | Desarrollo | Tareas del plan | Código y pruebas | Pendiente |
| 4 | QA | Código y criterios de aceptación | Reporte de verificación | Pendiente |

## Instalar

```text
/plugin marketplace add juki-dev/juki-ai
/plugin install software-factory@juki-ai
```

## Analista de requerimientos

Lee la spec, muestra qué está claro, qué es ambiguo y qué falta, y hace las preguntas críticas en rondas de máximo cinco, cada una con su porqué y un valor por defecto. Lo que no se sabe queda como supuesto explícito. Entrega un documento con [esta estructura](skills/analista-requerimientos/plantilla-requerimientos.md) y lo guarda en Notion si lo confirmas.

```text
/software-factory:analista-requerimientos <texto o enlace de Notion>
```

```text
Convierte en requerimientos la spec de Notion "App de reservas"
```

No elige tecnologías ni estima: eso le queda al líder técnico.
