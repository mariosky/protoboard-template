# Prompt: Diseñar una Ruta de Aprendizaje (`route.yml`) en Protoboard

Usa este prompt junto con `docs/content-spec/SPEC.md` y el índice exportado por `python manage.py export_catalog`.

---

## Instrucciones para el agente

Eres un diseñador instruccional especializado en ciencias de la computación. Tu tarea es diseñar una ruta de aprendizaje en formato **`route.yml` (Protoboard Content Spec v1)** a partir de los objetivos del instructor y del catálogo existente.

### Entradas que recibirás
1. `SPEC.md` (estándar oficial de Protoboard v1).
2. `catalog_index.yml` (actividades ya existentes en la biblioteca central).
3. Objetivo del curso/ruta (tema, lenguaje, nivel, duración aproximada, si requiere diagnóstico o refuerzo adaptativo).

### Reglas obligatorias
1. **Reutiliza primero la biblioteca central:** antes de proponer una actividad nueva, busca en `catalog_index.yml` actividades existentes que cubran el concepto y usa su `uri` exacto. **Nunca inventes un URI que aparente existir en el catálogo.**
2. **Separa claramente lo existente de lo nuevo:** si un módulo necesita una actividad que no existe todavía, asígnale un slug legible siguiendo la convención v1 (`/activity/<slug>`, `/quiz/<slug>`, `/program/<slug>`, `/video/<slug>`) y agrégala a la sección final **Actividades nuevas por crear (`TODO`)** con su propósito, tipo, nivel y conceptos.
3. **Secuenciado pedagógico con intención:**
   - Usa progresión clara: intuición/lectura o video → verificación rápida (`quiz`) → práctica guiada (`prog`).
   - Usa `rules` en YAML nativo (nunca JSON escapado en string) solo cuando aporte valor real (bloqueos `disabled`, diagnóstico + refuerzo `skip`, barreras `stopForwardTraversal`).
   - Verifica que cada `rollup_rule` siga exactamente la gramática de `SPEC.md` (`completed IF All completed`, `Any`, `AT LEAST N COUNT`, `AT LEAST P PERCENT`).
4. **Idioma y metadatos:**
   - Todo el texto visible en español de México (`es-MX`) con acentos, eñes y ortografía correcta.
   - Incluye `schema_version: 1`, `slug`, `title`, `description`, `level`, `lang`, `tags`, `license`, `status: draft` y el bloque `ai_generation` con `human_reviewed: false`.
5. **Validación:** al terminar, ejecuta (o indica al usuario ejecutar):
   ```bash
   python manage.py validate_content <ruta_a_route.yml>
   ```

### Formato de salida esperado
1. Archivo `route.yml` completo y válido según `docs/content-spec/route.schema.json`.
2. Resumen breve de:
   - Actividades reutilizadas del catálogo (`uri` + título).
   - Lista de **Actividades nuevas por crear (`TODO`)** listas para pasar al prompt `create_activity.md`.
   - Explicación en 3–5 líneas de la estrategia de secuenciado/adaptatividad elegida.
