# Diseño — <nombre del proyecto> — ED-<n>

**Estado:** Borrador sin herramienta de diseño | Lista para revisión | Aprobada
**Fecha:** <AAAA-MM-DD> · **Encargo:** <enlace a la sección ED del documento de arquitectura> · **Herramienta:** Figma | Claude Design | Ninguna

## 1. Enlaces

| Pantalla o flujo | Enlace al diseño |
| --- | --- |
| | Figma: … / Claude Design: … / No aplica (borrador) |

Si el diseño se hizo en Claude Design, anota también qué exportación se usó (HTML, carpeta o paquete para Claude Code) y dónde quedó.

## 2. Navegación

```mermaid
flowchart LR
  inicio["Inicio"] --> lista["Listado"]
  lista --> detalle["Detalle"]
  detalle --> editar["Editar"]
  editar -- "guardar" --> detalle
```

## 3. Pantallas

### <Nombre de la pantalla>
- **Propósito:** qué consigue aquí el usuario.
- **RF:** RF-01, RF-02 · **Roles:** …
- **Estructura:** las partes de la pantalla, de arriba abajo.
- **Muestra:** datos que lee.
- **Envía:** datos y acciones que manda.
- **Estados:** vacío, cargando, error, sin permisos y casos alternos, con lo que ve el usuario en cada uno.

## 4. Sistema de diseño

El que se usó (enlace) o lo mínimo que se definió: colores, tipografía y componentes base.

## 5. Decisiones de experiencia de usuario

| Decisión | Por qué | Alternativa descartada |
| --- | --- | --- |
| | | |

## 6. Impacto en la arquitectura

Lo que el líder técnico tiene que revisar para cerrar la arquitectura.

| Tipo | Detalle | Pantalla |
| --- | --- | --- |
| Dato nuevo / Acción nueva / Tiempo real / Archivos o imágenes / Otro | | |

Si no hay impacto, escribe "Ninguno: el diseño usa solo los datos disponibles del encargo".

## 7. Preguntas abiertas

| Id | Pregunta | Bloquea | Quién responde |
| --- | --- | --- | --- |
| | | | |
