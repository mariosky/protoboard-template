# Protoboard Content Spec v1 (`activity.yml` & `route.yml`)

Especificación oficial **Content-as-Code** para crear, validar, versionar e importar actividades y rutas de aprendizaje en Protoboard — tanto por autores humanos como asistidos por LLMs/agentes.

## Principios

1. **Los archivos fuente son la única fuente de verdad:** cada actividad vive en una carpeta (`activity.yml` + Markdown + código) y cada ruta en un archivo `route.yml` (o `.json` legado del Course Builder).
2. **Biblioteca central reutilizable:** las actividades viven en una biblioteca compartida y las rutas las componen por `uri`, evitando duplicación.
3. **URIs flexibles (UUID o slug):** se soportan tanto UUIDv4 (ideal para creación distribuida sin colisiones) como slugs legibles (ideal para autoría en Git y generación con prompts).
4. **Trazabilidad OER e IA:** autoría, licencia, fuente original y participación de IA (`ai_generation`) son ciudadanos de primera clase.
5. **Sin dependencia de Object Storage (BYO Assets):** las imágenes son opcionales (`image` + `image_alt`) y aceptan URLs `https://` externas o archivos ligeros relativos (`./...`, preferentemente SVG/WebP o diagramas Mermaid en Markdown).

---

## 1. Estándar de Actividad (`activity.yml`)

### Estructura de carpetas por tipo

| `type` | Archivos en la carpeta | Notas |
|---|---|---|
| `text` | `activity.yml`, `content.md` | Lectura o guía técnica en Markdown (soporta código con resaltado, tablas, notas al pie y Mermaid). Se recomienda iniciar con la introducción o `##` y dejar `title` en `activity.yml` como título principal (aunque la plantilla evita duplicar el `<h1>` si el Markdown ya inicia con `# Título`). |
| `video` | `activity.yml`, `content.md` *(opcional)* | Requiere `youtube_id` (y opcionalmente `url`, `start_seconds`, `end_seconds`, `duration`). |
| `quiz` | `activity.yml`, `content.md` *(opcional)* | Define `questions` en `activity.yml` (o en `questions.json`). |
| `prog` | `activity.yml`, `instructions.md`, `initial_code.<ext>`, `correct_code.<ext>`, `unit_test.<ext>` | Opcionales: `introduction.md` (si `exercise_kind: concept`), `hints.md` (se renderiza en pestaña *Pistas*), `reg_exp.txt`. |

### Convención de `uri`

Formato: `/<prefijo>/<identificador>` donde `<identificador>` es un UUIDv4 o un slug alfanumérico con guiones/guiones bajos (`[0-9a-zA-Z_-]+`):

- Lectura (`text`): `/activity/<slug-o-uuid>`
- Video (`video`): `/video/<slug-o-uuid>`
- Quiz (`quiz`): `/quiz/<slug-o-uuid>`
- Programación (`prog`): `/program/<slug-o-uuid>`

> `uri` es el campo canónico. El importador completa `_id = uri` automáticamente para compatibilidad con documentos legados.

### Campos de `activity.yml`

```yaml
schema_version: 1
uri: /program/csharp-constructores-producto
type: prog                          # text | video | quiz | prog
title: Constructores en C#
description: Implementa un constructor con parámetros para inicializar un objeto Producto.
lang: csharp                        # csharp | python | javascript | elixir | clojure | prolog | ... (requerido en prog)
locale: es-MX                       # idioma editorial (BCP-47)
level: principiante                 # principiante | intermedio | avanzado
estimated_minutes: 15               # opcional, entero positivo
tags:
  - csharp
  - poo
  - constructores

# Versionado ligero y ciclo de vida (opcional)
version: "1.0"
status: active                      # active | draft | deprecated
superseded_by: null                 # URI del reemplazo si status == deprecated

# Metadatos pedagógicos (opcionales, útiles para prompts e investigación)
concepts:
  - constructores
  - encapsulamiento
prerequisites:
  - clases-basicas
learning_objectives:
  - Definir un constructor con parámetros en una clase de C#.

# Imagen descriptiva opcional (BYO URL externa o ruta relativa ./...)
image: null                         # ej. https://... o ./cover.svg
image_alt: null

# Autoría, procedencia y licencia (OER)
author:
  name: Mario García Valdez
  role: author                      # author | source-author | adapter-editor | human-editor
contributors:
  - name: "Claude / GPT / Gemini"
    role: ai-assistant              # ai-assistant | adapter-editor | upstream-contributor | reviewer
    provider: "..."
    model: "..."
license: "CC BY-SA 4.0"             # SPDX o nombre claro (MIT, CC BY 4.0, CC BY-SA 4.0, etc.)
license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
source: null                        # ej. "Exercism C# Track"
source_url: null

# Si es una adaptación de contenido externo (opcional)
adaptation:
  adapted_from: null
  adapted_by: null
  notes: null

# Si participó un modelo de IA (recomendado registrar siempre)
ai_generation:
  used: true
  mode: draft-assisted              # generated | draft-assisted | translated | reviewed
  generated_parts:
    - instructions
    - hints
  human_reviewed: false             # cambiar a true tras revisión humana
  reviewed_by: null
  review_date: null                 # YYYY-MM-DD
  prompt_summary: "Generar ejercicio introductorio sobre constructores en C#."
```

#### Campos específicos por tipo

- **Video (`type: video`):**
  ```yaml
  youtube_id: z8081SqOILQ
  url: https://www.youtube.com/watch?v=z8081SqOILQ
  start_seconds: 0          # opcional (acepta legado startSeconds)
  end_seconds: null         # opcional (acepta legado endSeconds)
  duration: "08:45"         # opcional
  ```

- **Quiz (`type: quiz`):**
  ```yaml
  satisfied_at_least: 2     # mínimo de respuestas correctas para aprobar
  questions:
    - id: 1
      question: "En C#, ¿cuál es la diferencia entre un campo y una propiedad?"
      interaction: simpleChoice         # simpleChoice | choiceInteraction | textEntryInteraction
      type: radio                       # radio | multi | str
      options:
        - "La propiedad controla la lectura/escritura de un campo privado."
        - "Un campo siempre es público."
        - "Son sinónimos."
      answer: [1, 0, 0]                 # vector binario de igual longitud que options (para radio/multi)
      hints:
        - "Piensa en encapsulamiento y descriptores get/set."
      answer_text:
        - "Las propiedades encapsulan el acceso a campos."

    - id: 2
      question: "¿Cómo se llama la palabra clave implícita que recibe el valor en un setter?"
      interaction: textEntryInteraction
      type: str
      answer: value
      answer_text:
        - value
  ```

- **Programación (`type: prog`):**
  - `exercise_kind: concept` *(opcional)*: concatena `introduction.md` + `instructions.md` en la pestaña *Lectura*.
  - `hints.md` *(opcional)*: cada encabezado `## ...` se convierte en una pista desplegable en la pestaña *Ayuda*.
  - Regla de idioma recomendada (`es-MX`): prosa, comentarios y mensajes de error al estudiante en español con ortografía completa; identificadores de código (clases, métodos, variables) consistentes con la convención del lenguaje/fuente.
  - **Contrato del sandbox Python (`lang: python`):** `initial_code.py`/`correct_code.py` y `unit_test.py` se concatenan en un mismo script (no usar `from solution import ...`). `unit_test.py` debe definir exactamente `class Test(unittest.TestCase):` y escribir docstrings breves en español en cada método `test_*` (se muestran al estudiante como descripción de cada prueba).
  - **Contrato del sandbox C# (`lang: csharp`):** pruebas xUnit (`[Fact]`/`[Theory]`) compiladas junto con el código del estudiante en el mismo proyecto.
  - **Contrato del sandbox Elixir (`lang: elixir`):** `initial_code.exs`/`correct_code.exs` y `unit_test.exs` se cargan con `Code.require_file` en un mismo proceso BEAM; `unit_test.exs` define uno o más módulos estándar con `use ExUnit.Case` y casos `test "descripción en español" do ... end` (sin necesitar `mix` ni `ExUnit.start()`).
  - **Contrato del sandbox Erlang (`lang: erlang`):** `initial_code.erl`/`correct_code.erl` y `unit_test.erl` declaran su `-module(nombre).` y se compilan con `erlc` y ejecutan con `eunit` (`-include_lib("eunit/include/eunit.hrl").`, usando generadores `*_test_()` con tuplas `{"descripción en español", fun() -> ?assertEqual(...) end}` o funciones `*_test()`).

### Regla de versionado ligero

- **Cambios menores** (typos, claridad en instrucciones, nuevas pistas sin cambiar contrato de pruebas): mantener el mismo `uri`, incrementar `version` (`"1.0"` → `"1.1"`) y apoyarse en Git para el historial.
- **Cambios incompatibles** (cambia la firma de métodos, pruebas o problema cuando ya existen entregas): crear un nuevo `uri` y marcar el anterior con `status: deprecated` y `superseded_by: /program/...`.

---

## 2. Estándar de Ruta (`route.yml`)

Una ruta compone actividades de la biblioteca central en un árbol de módulos con reglas de secuenciado y avance (*rollup*). El importador (`import_course`) acepta tanto `route.yml` como `.json` legado del Course Builder.

```yaml
schema_version: 1
slug: csharp-poo-fundamentos
uri: /activity/csharp-poo-fundamentos   # opcional; por defecto /activity/<slug>
title: "POO en C#: Clases, Constructores y Herencia"
description: "Ruta práctica con diagnóstico inicial, refuerzo adaptativo y ejercicios evaluados."
level: principiante                     # principiante | intermedio | avanzado
lang: csharp
locale: es-MX
status: draft                           # draft | published
tags:
  - csharp
  - poo
  - ruta
image: null
image_alt: null

author:
  name: Mario García Valdez
  role: author
license: "CC BY-SA 4.0"
license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
source: null
source_url: null

ai_generation:
  used: true
  mode: draft-assisted
  human_reviewed: false
  prompt_summary: "Diseñar ruta de POO en C# reutilizando biblioteca actual."

rollup_rule: "completed IF All completed"
modules:
  - id: mod-1-diagnostico
    name: "Módulo 1: Diagnóstico inicial"
    uri: /activity/csharp-poo-mod-1-diagnostico   # opcional; se deriva de slug + id si se omite
    rollup_rule: "completed IF All completed"
    items:
      - uri: /quiz/db3d6a34-c1b5-11ed-afa1-0242ac120002
        name: "Quiz diagnóstico"                  # opcional; si se omite se toma el título de la actividad
        attempt_limit: 2
        choice_exit: false

  - id: mod-2-refuerzo
    name: "Módulo 2: Refuerzo remedial"
    rollup_rule: "completed IF Any completed"
    rules:
      mode: all                                   # all | any
      conditions:
        - scope: activity                         # activity | user
          uri: /quiz/db3d6a34-c1b5-11ed-afa1-0242ac120002
          field: num_attempts                     # progress_status | objective_measure | num_attempts | ...
          operator: ">="                          # == | != | > | >= | < | <= | in | not_in
          value: 1
        - scope: activity
          uri: /quiz/db3d6a34-c1b5-11ed-afa1-0242ac120002
          field: objective_measure
          operator: "<"
          value: 80
      then: enabled                               # enabled | disabled | skip | stopForwardTraversal | hiddenFromChoice
      else: skip
    items:
      - uri: /activity/7330df52-8b90-11e7-9241-3401663b8331
      - uri: /video/337ce730-3aab-11f1-a483-eba72d07dd46
```

### Gramática soportada para `rollup_rule`

- `completed IF All completed`
- `completed IF Any completed`
- `completed IF AT LEAST <N> COUNT completed` (ej. `completed IF AT LEAST 2 COUNT completed`)
- `completed IF AT LEAST <P> PERCENT completed` (ej. `completed IF AT LEAST 0.5 PERCENT completed`)

También se soportan módulos anidados (`modules` dentro de un módulo) cuando se necesite más de un nivel de jerarquía.

> **Valor por defecto de `choice_exit`:** si no se especifica en un `item`, es `false` para actividades evaluadas (`/program/`, `/quiz/` — solo se completan al aprobar) y `true` para lecturas y videos (`/activity/`, `/video/` — se completan al avanzar).

---

## 3. Manifiesto de Repositorio de Contenido (`manifest.yml`)

Un repositorio Git de contenido puede incluir un archivo `manifest.yml` en su raíz para declarar exactamente qué colecciones de actividades y rutas deben validarse, exportarse e importarse (evitando procesar carpetas de borradores o respaldos):

```yaml
schema_version: 1
name: "AulaCode — Biblioteca de Contenidos"
collections:
  - activities/python_secuencias
  - activities/csharp_constructores
  - activities/elixir_pattern_matching
routes_dir: routes
```

Cuando un directorio contiene `manifest.yml`, todos los comandos CLI (`validate_content`, `export_catalog --from-dir`, `import_activities`, `import_course` y `deploy/scripts/sync_content.sh`) lo detectan automáticamente.

---

## 4. Flujo CLI recomendado (Validar → Exportar Catálogo → Importar)

```bash
# 1. Exportar índice compacto de la biblioteca actual (contexto para prompts/LLMs)
python manage.py export_catalog --from-dir /ruta/al/repo-contenido --format yaml --output catalog_index.yml

# 2. Validar todo el repositorio (usa manifest.yml automáticamente si existe)
python manage.py validate_content /ruta/al/repo-contenido

# 3. Importar actividades y rutas a PostgreSQL
python manage.py import_activities /ruta/al/repo-contenido
python manage.py import_course /ruta/al/repo-contenido --author Mario

# 4. En producción (pull + validación + importación, solo si cambió el remoto)
/opt/protoboard/deploy/scripts/sync_content.sh /opt/actividades mario --if-changed
```

Consulta la guía de estilo editorial en [`docs/content-spec/STYLE_GUIDE.md`](./STYLE_GUIDE.md) y las plantillas de prompts en [`docs/content-spec/prompts/`](./prompts/) (incluyendo [`generate_complete_route.md`](./prompts/generate_complete_route.md)) para diseñar rutas y generar actividades conforme a este estándar.
