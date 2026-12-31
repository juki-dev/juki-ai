# Arquitectura — <nombre del proyecto>

**Estado:** Listo para construcción | Pendiente de diseño (ED-01) | No listo (falta: …), que puede ir junto con Pendiente de diseño
**Versión:** 1 · **Fecha:** <AAAA-MM-DD> · **Requerimientos:** <enlace al documento de requerimientos, versión> · **Costos:** <enlace al análisis de costo, o "pendiente">

Las secciones que no apliquen se dejan con "No aplica" y una línea de por qué.

## 1. Resumen

Tres a cinco líneas: qué se construye, la idea central de la arquitectura y por qué es la más simple que cumple los requerimientos.

## 2. Vista general

Roles, componentes del sistema y sistemas externos.

```mermaid
flowchart LR
  rol1["Rol 1"]
  subgraph sistema["Nombre del proyecto"]
    web["Aplicación web"]
    api["API"]
    db[("Base de datos")]
  end
  ext1["Sistema externo"]
  rol1 -- "usa" --> web
  web -- "HTTPS" --> api
  api -- "lee y escribe" --> db
  api -- "notifica" --> ext1
```

## 3. Componentes

| Componente | Responsabilidad | RF que cubre | Tecnología |
| --- | --- | --- | --- |
| | | RF-01, RF-02 | |

## 4. Decisiones de arquitectura

### DA-01 — <decisión corta>
- **Decisión:** qué se elige.
- **Alternativas descartadas:** cuáles y por qué no.
- **Por qué:** el requerimiento, restricción o preferencia que la justifica (RF, RNF, restricción, respuesta P<n> o supuesto S<n>).
- **Consecuencia que se acepta:** lo que cuesta esta decisión.

## 5. Modelo de datos

```mermaid
erDiagram
  USUARIO ||--o{ PUBLICACION : "escribe"
  PUBLICACION ||--o{ COMENTARIO : "tiene"
  USUARIO ||--o{ COMENTARIO : "escribe"
  USUARIO {
    string id
    string nombre
  }
  PUBLICACION {
    string id
    string texto
    datetime creada
  }
  COMENTARIO {
    string id
    string texto
  }
```

Cómo se guardan y consultan los datos (patrones de acceso, índices, retención) y qué datos son sensibles.

## 6. Integraciones

| Sistema | Para qué | Cómo se conecta | Qué pasa si falla |
| --- | --- | --- | --- |
| | | API REST / evento / archivo | |

## 7. Flujo principal

El mismo recorrido del brief visual de los requerimientos, pasando por los componentes.

```mermaid
sequenceDiagram
  actor usuario as Rol 1
  participant web as Aplicación web
  participant api as API
  participant db as Base de datos
  usuario->>web: Inicia la acción
  web->>api: Envía la solicitud
  api->>db: Guarda los datos
  db-->>api: Confirmación
  api-->>web: Resultado
  web-->>usuario: Muestra el resultado
```

## 8. Cómo se cumplen los no funcionales

| RNF | Mecanismo | Cómo se verifica |
| --- | --- | --- |
| RNF-01 | | |

## 9. Seguridad

- **Autenticación:** cómo entra cada rol.
- **Autorización:** quién puede hacer qué y dónde se comprueba.
- **Secretos:** dónde viven y quién los rota.
- **Datos sensibles:** cuáles son y cómo se protegen.

## 10. Despliegue y entornos

Dónde corre cada componente, qué entornos hay (por ejemplo, desarrollo y producción), y cómo se despliega. Sin detalle de configuración.

## 11. Observabilidad y monitoreo

**Herramienta:** Sentry (DA-…), más las métricas del proveedor de nube para lo que la aplicación no ve. Si es otra, por qué.

| Qué se observa | Con qué | Dónde se instrumenta |
| --- | --- | --- |
| Errores sin manejar | | Cada componente con código |
| Rendimiento del flujo principal | | |
| Logs | | |
| Tareas programadas y colas | | |
| Disponibilidad | | |

| Alerta | Se dispara cuando | A quién y por dónde | Qué se hace | RNF |
| --- | --- | --- | --- | --- |
| | | | | |

- **Contexto de cada evento:** entorno, versión desplegada e identificador para seguir una petición entre componentes.
- **Qué no se envía:** datos personales, credenciales y cuerpos de petición que se filtran.
- **Muestreo y retención:** porcentaje de trazas por entorno y días que se guardan los logs.

## 12. Trazabilidad

| RF (prioridad Debe) | Componentes | Incremento |
| --- | --- | --- |
| RF-01 | | 1 |

## 13. Riesgos técnicos

| Riesgo | Impacto | Mitigación |
| --- | --- | --- |
| | Alto / Medio / Bajo | |

## 14. Orden de construcción

| Incremento | Qué entrega | RF | Complejidad |
| --- | --- | --- | --- |
| 1 | Recorrido completo del flujo principal, mínimo, con captura de errores y alertas básicas | | Baja / Media / Alta |

## 15. Interfaz y encargo de diseño

**¿Hay cambios de interfaz?** Sí / No. Si es No, esta sección termina aquí.

### ED-01 — <nombre del encargo>
- **Estado:** Abierto | Cerrado (entrega: <enlace>)
- **Qué se diseña:**

  | Pantalla o flujo | RF | Rol |
  | --- | --- | --- |
  | | RF-01 | |

- **Por qué:** objetivo del usuario en estos flujos y métrica de éxito del proyecto.
- **Estados que debe cubrir:** vacío, cargando, error, sin permisos y los casos alternos de los RF.
- **Restricciones:** plataformas, accesibilidad, marca o sistema de diseño, enlace a Figma si ya existe.
- **Datos disponibles por pantalla:** qué puede mostrar y enviar cada una según el modelo de datos.
- **Qué se necesita de vuelta:** entrega de diseño con enlaces (Figma o Claude Design), inventario de pantallas, navegación, estados y el impacto en la arquitectura (datos nuevos, acciones nuevas, tiempo real, archivos o imágenes).
- **Secciones de este documento que esperan el diseño:** por ejemplo, contratos de la API por pantalla y partes del modelo de datos.

## 16. Competencias para el equipo de agentes

Lo específico de este proyecto que un agente necesita saber para construirlo. Es la entrada de la estación que genera las skills y los agentes.

| Competencia | Por qué hace falta | Dónde se usa |
| --- | --- | --- |
| | DA-01, RF-03 | Incremento 1 |

## 17. Supuestos y preguntas abiertas

| Id | Tipo | Texto | Riesgo o qué bloquea | Quién responde |
| --- | --- | --- | --- | --- |
| S1 | Supuesto | | | |
| P1 | Pregunta | | | |

## Definición de listo

- [ ] Cada componente tiene un RF o RNF que lo justifica.
- [ ] Cada RF de prioridad Debe está cubierto por al menos un componente.
- [ ] Cada RNF tiene un mecanismo concreto y una forma de verificarlo.
- [ ] Las decisiones importantes tienen su DA con alternativas descartadas.
- [ ] Autenticación, autorización, secretos y datos sensibles están resueltos.
- [ ] La observabilidad dice qué se mide, con qué, qué alertas hay, a quién le llegan y qué datos no se envían.
- [ ] El orden de construcción empieza por un recorrido completo del flujo principal, con captura de errores y alertas básicas.
- [ ] Las competencias para el equipo de agentes son específicas del proyecto.
- [ ] Ninguna pregunta abierta bloquea el primer incremento.
- [ ] Si hay cambios de interfaz, el encargo ED está cerrado (si está abierto, el estado es "Pendiente de diseño").

## Historial de cambios

| Versión | Fecha | Cambio |
| --- | --- | --- |
| 1 | | Versión inicial |
