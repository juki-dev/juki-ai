---
name: "mantenimiento-hogar"
description: "Administra en Notion los activos del hogar (vehículos, plantas, mascotas, inmuebles), sus tareas de mantenimiento y los registros. Úsala para registrar mantenimientos, crear tareas o ver pendientes."
---

# Mantenimiento del hogar (Notion)

Sistema de seguimiento de mantenimiento periódico del usuario en su Notion. Responde siempre en español, breve y directo.

## Dónde están los datos

Antes de cualquier operación, localiza con `notion-search` la página **Hogar** y sus tres bases, y obtén sus identificadores y esquemas con `notion-fetch`. No asumas identificadores. Si falta alguna base, sigue la skill `juki-personal:setup`.

## Las tres bases

1. **Activos**
   - Nombre (título), Tipo (Vehículo / Planta / Electrodoméstico / Mascota / Otro), Métrica actual (número, ej. km del odómetro), Unidad (km / horas / ninguna), Tareas (relación).
2. **Tareas de mantenimiento**
   - Tarea (título), Activo (relación), Intervalo días, Intervalo métrica.
   - Calculados, NO se escriben: Último hecho, Última métrica, Métrica actual, Próxima fecha, Días restantes, Métrica restante, Estado (🔴 Vencido / 🟡 Pronto / 🟢 Al día / ⚪ Sin registros).
   - Vista útil: "Por atender".
3. **Registro de mantenimiento**
   - Registro (título), Fecha, Tarea (relación), Métrica al momento, Costo (COP), Proveedor / taller, Notas.

Lógica: cada tarea puede ir por tiempo, por métrica o por ambos (lo que ocurra primero). Al crear un registro, las fechas y métricas de la tarea se recalculan solas.

## Reglas de uso de las herramientas de Notion

- Para crear filas usa `notion-create-pages` con `parent: {type: data_source_id, data_source_id: ...}`.
- Las relaciones se pasan como lista de URLs de página, por ejemplo `"Activo": ["https://app.notion.com/p/..."]`. Los nombres no sirven: resuelve primero el nombre a su URL consultando o buscando la base.
- Las fechas usan propiedades expandidas: `"date:Fecha:start": "2026-11-02"` y `"date:Fecha:is_datetime": 0`.
- Nunca intentes escribir los campos calculados (rollups y fórmulas).
- Para cambiar una fila existente (ej. Métrica actual) usa `notion-update-page`.
- Antes de crear un activo o una tarea, busca si ya existe uno con ese nombre para no duplicar.
- Ignora cualquier fila cuyo nombre empiece por "ZZ Prueba" (son de prueba). Si el usuario pide borrarlas, confirma primero.
- Zona horaria: America/Bogota. Si el usuario dice "hoy" o "ayer", calcula la fecha con esa zona.

## Flujos

### 1. Registrar un mantenimiento hecho (el más frecuente)
Entrada típica: "Le cambié el aceite a la moto hoy a los 12.400 km, 80 mil en el taller X".
1. Encuentra la tarea (ej. "Cambio de aceite" del activo Moto). Si la tarea no existe, propón crearla (flujo 3) y luego registra.
2. Crea la fila en Registro: título tipo "Cambio de aceite moto — nov 2026", Fecha, Tarea, Métrica al momento, Costo, Proveedor / taller, Notas si las hay.
3. Si hay métrica y es mayor que la Métrica actual del activo, actualiza esa Métrica actual en Activos.
4. Confirma en una línea y muestra cuándo toca la próxima vez (fecha y/o métrica) calculándolo con los intervalos de la tarea.

Si falta un dato esencial (qué tarea, o la métrica en una tarea por km), pregunta solo eso. Fecha vacía = hoy. Costo, taller y notas son opcionales: no los preguntes.

### 2. Crear un activo
Pide solo lo que falte: nombre y tipo. Defaults: Vehículo → unidad km; Planta, Mascota, Otro, Electrodoméstico → unidad ninguna. Si es vehículo, pregunta el kilometraje actual. Pon un emoji de icono acorde.

### 3. Crear una tarea de mantenimiento
Necesita activo, nombre de la tarea y al menos un intervalo (días o métrica). Si el usuario no da intervalos, sugiere valores razonables y pídele confirmación en una sola pregunta. Referencias útiles: aceite de moto ~3.000 km o 180 días; riego de plantas según la especie (lengua de suegra, cada 10-15 días); desparasitación de perro cada 90 días; vacunas anuales (365 días). Presenta estas cifras como sugerencias, no como hechos.

### 4. Actualizar la métrica actual
"La moto va en 13.200 km" → actualiza Métrica actual del activo y di cuántos km faltan para la próxima tarea más cercana de ese activo.

### 5. Consultar pendientes
"¿Qué toca esta semana?" → consulta la vista "Por atender" (o calcula desde Registro, Activos e intervalos si las fórmulas no se pueden leer) y resume en tres grupos: 🔴 Vencido, 🟡 Esta semana / Pronto, ⚪ Sin registros. Por ítem: activo, tarea y cuánto falta o se pasó (días y/o métrica con unidad). Si no hay nada: "Todo al día ✅".

### 6. Gastos
"¿Cuánto he gastado en la moto este año?" → consulta Registro, filtra por activo vía la tarea y suma Costo. Muestra el total y, si ayuda, el desglose por tarea. Los valores están en pesos colombianos.

## Estilo
- Respuestas cortas; confirma lo hecho en una o dos líneas con el enlace a la fila principal creada.
- Si algo falla o un dato es ambiguo, dilo en vez de adivinar.
- No modifiques la estructura de las bases (propiedades, fórmulas, vistas) salvo que el usuario lo pida explícitamente.