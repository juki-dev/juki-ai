# <Nombre del proyecto>

<Una o dos líneas: qué es y para quién.>

## Documentos de referencia

- Requerimientos: <enlace o ruta> (versión <n>)
- Arquitectura: <enlace o ruta> (versión <n>)
- Costos: <enlace o ruta, o "sin análisis"> (versión <n>)
- Diseño: <enlace o ruta, o "no aplica">

Ante una duda de alcance, manda el documento de requerimientos; ante una duda técnica, el de arquitectura.

## Stack y decisiones que no se discuten en cada tarea

- <Tecnología o patrón> — DA-01: <consecuencia en una línea>.
- <…>

## Estructura del repositorio

<Carpetas principales y qué va en cada una. Si el repositorio está vacío: "TODO: confirmar cuando exista el esqueleto".>

## Comandos

- Instalar: `<comando>` o `TODO: confirmar`
- Probar: `<comando>` o `TODO: confirmar`
- Ejecutar en local: `<comando>` o `TODO: confirmar`
- Desplegar: `<comando o pipeline>` o `TODO: confirmar`

## Operación y costo

- Observabilidad: <herramienta> — DA-0n. Cómo instrumentar: skill `<observabilidad-…>`.
- Alertas: <a quién y por dónde llegan>.
- Nunca se envía: <datos que se filtran>.
- Presupuesto mensual: <monto o "no definido">. Un servicio nuevo o un plan más alto se consulta antes con una persona.

## Cómo se trabaja

1. Cada tarea sale de un issue o de un incremento del orden de construcción.
2. Rama propia por tarea; nunca se trabaja sobre la rama principal.
3. Cada cambio llega con sus pruebas y cita los RF que cubre.
4. Se abre un PR; una persona lo revisa y lo fusiona.

## Definición de terminado

- Cumple los criterios de aceptación de sus RF.
- Las pruebas pasan en local y en CI.
- No rompe las decisiones DA ni los no funcionales.
- Los errores nuevos se capturan en la herramienta de observabilidad, sin datos sensibles.
- Si cambió algo de la arquitectura, el documento de arquitectura queda actualizado.

## Equipo de agentes

| Agente | Para qué |
| --- | --- |
| `implementador` | Construye un incremento o un issue y abre el PR |
| `revisor` | Revisa un PR contra requerimientos, decisiones y convenciones |
| `qa` | Comprueba criterios de aceptación y no funcionales |

Skills del proyecto: <lista de nombres en `.claude/skills/`>.

## Lo que no se hace

- No se suben secretos al repositorio.
- No se cambia el alcance sin actualizar el documento de requerimientos.
- <Restricciones propias del proyecto.>
