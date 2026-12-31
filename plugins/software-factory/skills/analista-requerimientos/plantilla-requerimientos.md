# Requerimientos técnicos — <nombre del proyecto>

**Estado:** Listo para diseño técnico | No listo (falta: …)
**Versión:** 1 · **Fecha:** <AAAA-MM-DD> · **Fuente:** <enlace a la spec (Notion, issue de GitHub o GitLab) o "chat">

## Brief visual

Cómo entendió el analista el proyecto. Línea punteada: supuesto (con su id). Etiqueta que termina en `?`: pendiente de confirmar.

**Mapa del proyecto:** quién lo usa, qué hace el sistema y con qué se conecta.

```mermaid
flowchart LR
  subgraph usuarios["Usuarios"]
    rol1["Rol 1"]
    rol2["Rol 2"]
  end
  subgraph sistema["Nombre del proyecto"]
    cap1["Capacidad 1"]
    cap2["Capacidad 2"]
    cap3["Capacidad 3?"]
  end
  subgraph fuera["Fuera de alcance"]
    no1["Lo que no entra en esta entrega"]
  end
  ext1["Sistema externo"]
  rol1 --> cap1
  rol1 --> cap2
  rol2 --> cap3
  cap2 -. "S1" .-> ext1
```

**Flujo principal:** el caso de uso más importante, de punta a punta.

```mermaid
flowchart TD
  inicio(["Rol 1 inicia la acción"]) --> paso1["Paso 1"]
  paso1 --> dec1{"¿Se cumple la condición?"}
  dec1 -- "Sí" --> paso2["Paso 2"]
  dec1 -- "No" --> fallo1["Qué ve el usuario si falla"]
  paso2 --> fin(["Resultado para el usuario"])
```

## 1. Contexto y objetivo

- **Problema:** qué pasa hoy y a quién le duele.
- **Objetivo:** qué cambia cuando esto exista.
- **Métrica de éxito:** cómo se mide (número y plazo).

## 2. Usuarios y roles

| Rol | Descripción | Qué puede hacer |
| --- | --- | --- |
| | | |

## 3. Alcance

**Incluido en esta entrega**
- …

**Fuera de alcance**
- …

## 4. Requerimientos funcionales

### RF-01 — <nombre corto>
- **Prioridad:** Debe | Debería | Podría | No en esta entrega
- **Descripción:** Como <rol>, quiero <acción>, para <beneficio>.
- **Criterios de aceptación:**
  - Dado <contexto>, cuando <acción>, entonces <resultado>.
- **Casos alternos y errores:** …
- **Origen:** spec ("cita") | respuesta P<n> | supuesto S<n>

## 5. Requerimientos no funcionales

| Id | Categoría | Requerimiento medible | Origen |
| --- | --- | --- | --- |
| RNF-01 | Rendimiento | | |
| RNF-02 | Seguridad | | |
| RNF-03 | Disponibilidad | | |
| RNF-04 | Operación (monitoreo y alertas) | | |

Categorías habituales: rendimiento, escalabilidad, disponibilidad, seguridad, privacidad y normativa, auditoría, accesibilidad, compatibilidad (navegadores, dispositivos), operación (monitoreo, respaldos).

## 6. Datos

| Entidad | Datos principales | Origen | Volumen estimado | Sensible | Retención |
| --- | --- | --- | --- | --- | --- |
| | | | | Sí / No | |

## 7. Integraciones

| Sistema | Para qué | Dirección | Dueño | ¿Existe hoy? | Documentación |
| --- | --- | --- | --- | --- | --- |
| | | Entrada / Salida / Ambas | | | |

## 8. Restricciones

Fecha límite, presupuesto (de construcción y tope mensual de operación), tecnologías o proveedores impuestos, equipo disponible, normativa.

## 9. Supuestos

| Id | Supuesto | Riesgo si es falso | Quién confirma |
| --- | --- | --- | --- |
| S1 | | | |

## 10. Riesgos

| Riesgo | Impacto | Mitigación sugerida |
| --- | --- | --- |
| | Alto / Medio / Bajo | |

## 11. Preguntas abiertas

| Id | Pregunta | Bloquea | Responsable |
| --- | --- | --- | --- |
| P<n> | | RF-… / nada | |

## 12. Notas para el líder técnico

- **Decisiones técnicas abiertas:** lo que este documento deja deliberadamente sin decidir (arquitectura, stack, infraestructura).
- **Puntos de atención:** lo que puede complicar el diseño (integración incierta, volumen alto, datos sensibles).

## 13. Glosario

| Término | Significado en este proyecto |
| --- | --- |
| | |

## Definición de listo

- [ ] Objetivo y métrica de éxito definidos.
- [ ] Todos los roles identificados.
- [ ] Alcance incluido y excluido explícitos.
- [ ] Cada RF tiene prioridad y al menos un criterio de aceptación verificable.
- [ ] Cada RNF es medible, y hay al menos uno de operación.
- [ ] El tope mensual de operación está definido, o consta que no lo hay.
- [ ] Datos sensibles e integraciones identificados, con dueño.
- [ ] Ninguna pregunta abierta bloquea un RF con prioridad "Debe".
- [ ] Cada supuesto tiene quién lo confirma.
- [ ] El brief visual coincide con el alcance y con los RF de prioridad Debe, y el usuario lo confirmó después de las preguntas.

## Historial de cambios

| Versión | Fecha | Cambio |
| --- | --- | --- |
| 1 | | Versión inicial |
