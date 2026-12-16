---
name: setup
description: "Crea o completa en Notion los datos que usan las skills de juki-personal (CV en la página About me y bases de mantenimiento del hogar). Úsala tras instalar el plugin, o cuando otra skill no encuentre sus datos."
---

# Configuración de juki-personal

Los datos personales viven en el Notion del usuario, no en el plugin:

| Qué | Dónde |
| --- | --- |
| Datos del CV | Página **About me** |
| Mantenimiento del hogar | Página **Hogar**, con las bases Activos, Tareas de mantenimiento y Registro de mantenimiento |

## Pasos

1. Revisa con `notion-search` qué existe. Nunca sobrescribas contenido: completa o cambia solo lo que el usuario pida.
2. Pregunta qué quiere configurar (CV, mantenimiento del hogar o ambos).
3. CV: pide la hoja de vida actual (PDF, documento o texto) y llena la página con la estructura de `${CLAUDE_SKILL_DIR}/about-me.template.md`. No inventes ni completes con suposiciones; lo desconocido queda vacío.
4. Mantenimiento: si las bases no existen, dilo y ofrece crearlas con los campos que describe la skill `mantenimiento-hogar`.
5. Muestra un resumen de lo que vas a escribir y dónde, y pide confirmación antes de escribir.
