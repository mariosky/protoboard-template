# Prompt: Crear una Actividad (`text`, `quiz` o `prog`) para Protoboard

Usa este prompt junto con `docs/content-spec/SPEC.md` para generar una carpeta de actividad nueva lista para validar e importar a la biblioteca central.

---

## Instrucciones para el agente

Crea una actividad autocontenida en su propia carpeta siguiendo estrictamente **`docs/content-spec/SPEC.md`** (Content Spec v1) y **`docs/content-spec/STYLE_GUIDE.md`** (tono y estructura pedagógica `es-MX`).

### Reglas editoriales y técnicas obligatorias
1. **Idioma y estilo (`es-MX`):** sigue `STYLE_GUIDE.md` — español de México natural y fluido de aula universitaria (evita estilo telegráfico, modismos de España y analogías infantiles). Explica el concepto antes del código, incluye salidas esperadas y al menos un error común comentado.
2. **Estilo pedagógico:** progresivo y claro (intuición → ejemplo comentado → definición precisa → tabla comparativa → práctica → resumen). Si ayuda un diagrama, usa **Mermaid** en Markdown o un **SVG ligero** (no inventes URLs de imágenes inexistentes).
3. **Metadatos (`activity.yml`):**
   - `schema_version: 1`
   - `uri`: slug semántico único según el tipo (`/activity/<slug>`, `/quiz/<slug>`, `/program/<slug>`, `/video/<slug>`).
   - `type`, `title`, `description`, `lang`, `locale: es-MX`, `level`, `estimated_minutes`, `tags`, `concepts`, `prerequisites`, `learning_objectives`, `version: "1.0"`, `status: draft`, `license: "CC BY-SA 4.0"`.
   - Envuelve entre comillas dobles (`"..."`) cualquier cadena YAML que contenga dos puntos (`:`).
   - Registra el bloque `ai_generation` con `used: true`, `mode: generated` (o `draft-assisted`), `human_reviewed: false` y `prompt_summary`.
4. **Requisitos por tipo:**
   - **`text`:** `activity.yml` + `content.md` con ejemplos breves y bloques de código con lenguaje indicado (` ```csharp `, ` ```python `, etc.). Empieza el Markdown directo con el párrafo introductorio o `##` (sin repetir `# Título`, pues `title` viene de `activity.yml`).
   - **`quiz`:** `activity.yml` con 3–5 preguntas claras (`simpleChoice`, `choiceInteraction` o `textEntryInteraction`). En `simpleChoice`/`choiceInteraction`, `answer` debe tener la misma longitud que `options` y al menos un `1`; `satisfied_at_least` debe ser `<=` al total de preguntas. Incluye `hints` y `answer_text` explicativos.
   - **`prog`:** `activity.yml` + `instructions.md` + `hints.md` (secciones `## Pista 1`, `## Pista 2` progresivas) + `initial_code.<ext>` + `correct_code.<ext>` + `unit_test.<ext>`.
     - `initial_code` debe compilar/ejecutarse pero **fallar** las pruebas (sin resolver el ejercicio).
     - `correct_code` debe ser limpio, idiomático y **pasar el 100%** de `unit_test`.
     - Conserva identificadores consistentes con las convenciones del lenguaje; traduce comentarios y mensajes de excepción dirigidos al alumno.
     - En **Python (`lang: python`)**, el sandbox concatena código y pruebas en un solo archivo: define `class Test(unittest.TestCase):` en `unit_test.py` sin importar el archivo de solución, y pon un docstring claro en español en cada método `test_*`.
     - En **Elixir (`lang: elixir`)**, usa archivos `.exs` (`initial_code.exs`, `correct_code.exs`, `unit_test.exs`); en `unit_test.exs` define módulos estándar `use ExUnit.Case` con `test "descripción en español" do ... end` (sin `ExUnit.start()`).
     - En **Erlang (`lang: erlang`)**, usa archivos `.erl` (`initial_code.erl`, `correct_code.erl`, `unit_test.erl`) con `-module(...).` explícito; en `unit_test.erl` incluye `-include_lib("eunit/include/eunit.hrl").` y usa generadores `*_test_()` con etiquetas en español `{"descripción", fun() -> ?assertEqual(...) end}`.
5. **Verificación obligatoria antes de entregar:**
   - Valida el esquema con:
     ```bash
     python manage.py validate_content <carpeta_de_la_actividad>
     ```
   - Si es `type: prog`, verifica que `correct_code` pase todas las pruebas de `unit_test` y que `initial_code` falle.
