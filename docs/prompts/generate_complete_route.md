# Prompt Maestro: Generar una Ruta Completa de Aprendizaje para Protoboard

Usa este prompt con cualquier agente de código que tenga acceso al repositorio `protoboard` y al repositorio de contenido (`actividades`).

Sirve tanto para crear una ruta **desde cero** como para **adaptarla desde un libro o apuntes fuente** (opcional).

---

## Plantilla lista para copiar

```text
Crea una ruta completa de aprendizaje para Protoboard siguiendo estrictamente Content Spec v1 y la Guía de Estilo Editorial.

Parámetros de la ruta:
- Tema: <TEMA, ej. "Diccionarios y Conjuntos en Python" o "Programación Funcional en Python">
- Lenguaje: <LENGUAJE: python | csharp | elixir | erlang>
- Carpeta de actividades: /Users/mario/work/teaching/actividades/<NOMBRE_CARPETA>
- Archivo de ruta: /Users/mario/work/teaching/actividades/rutas/<NOMBRE_RUTA>.yml
- Material fuente opcional (libro/apuntes): <RUTA_AL_ARCHIVO_O_NINGUNO, ej. /Users/mario/work/teaching/books/python-book/docs-src/source/funcional.rst>

### Paso 1 — Lectura obligatoria antes de escribir archivos
Lee completos estos documentos:
1. /Users/mario/work/software/protoboard/docs/content-spec/SPEC.md
2. /Users/mario/work/software/protoboard/docs/content-spec/STYLE_GUIDE.md
3. /Users/mario/work/software/protoboard/docs/content-spec/prompts/design_route.md
4. /Users/mario/work/software/protoboard/docs/content-spec/prompts/create_activity.md
5. Si se indicó material fuente, léelo completo para conservar su voz técnica, ejemplos y rigor.
6. Revisa una ruta ya publicada como referencia en /Users/mario/work/teaching/actividades/rutas/ y exporta el catálogo existente para reutilizar actividades si aplica:
   DATABASE_URL=sqlite:///:memory: /Users/mario/work/software/protoboard/venv/bin/python /Users/mario/work/software/protoboard/manage.py export_catalog --from-dir /Users/mario/work/teaching/actividades /Users/mario/work/teaching/actividades/exercism_spanish /Users/mario/work/teaching/actividades/python_secuencias /Users/mario/work/teaching/actividades/csharp_constructores /Users/mario/work/teaching/actividades/elixir_pattern_matching /Users/mario/work/teaching/actividades/erlang_pattern_matching --lang <LENGUAJE> --format yaml

### Paso 2 — Estructura de la ruta (6 actividades)
- Módulo 1 (Fundamentos): 2 lecturas (`type: text`) + 1 quiz de 4 preguntas (`type: quiz`, `satisfied_at_least: 3`, desbloqueado al completar las lecturas).
- Módulo 2 (Práctica guiada, desbloqueado al completar Módulo 1): 2 ejercicios de programación (`type: prog`) con `instructions.md`, `hints.md`, `initial_code`, `correct_code` y `unit_test`.
- Módulo 3 (Reto integrador, desbloqueado al completar Módulo 2): 1 ejercicio integrador (`type: prog`).

### Paso 3 — Reglas editoriales y técnicas obligatorias
1. Sigue `STYLE_GUIDE.md` al pie de la letra:
   - Español de México (`es-MX`) natural y fluido, como clase universitaria de ingeniería (nunca estilo telegráfico ni modismos de España).
   - En lecturas: explica el concepto ANTES de cada bloque de código, muestra salidas comentadas, incluye al menos un error común comentado, al menos una tabla comparativa y una sección final `## Resumen`.
   - En ejercicios: incluye 2–3 tareas progresivas o especificación clara con al menos 3–4 ejemplos de entrada/salida que cubran casos borde (vacío, negativos/cero, ausentes, etc.), más 3 pistas progresivas en `hints.md`.
2. No pongas `# Título` al inicio de `content.md` ni `instructions.md` (el título proviene de `activity.yml`).
3. Envuelve entre comillas dobles ("...") cualquier cadena en YAML (`title`, `description`, `learning_objectives`, etc.) que contenga dos puntos (:).
4. Registra `ai_generation` con `human_reviewed: false` en cada `activity.yml` y en el archivo de ruta. Si usaste material fuente, acredítalo en `source:` y `adaptation:`.
5. Respeta el contrato exacto del sandbox de <LENGUAJE> definido en `SPEC.md`.

### Paso 4 — Quality Gate obligatorio (NO entregues hasta que todo pase)
1. Valida esquema e integridad referencial con 0 errores:
   DATABASE_URL=sqlite:///:memory: /Users/mario/work/software/protoboard/venv/bin/python /Users/mario/work/software/protoboard/manage.py validate_content /Users/mario/work/teaching/actividades/<NOMBRE_CARPETA> /Users/mario/work/teaching/actividades/rutas/<NOMBRE_RUTA>.yml --no-db
2. Ejecuta los 3 ejercicios con el tester real del lenguaje (Python `unittest`, .NET SDK para C#, `test_elixir.run_test`, o `test_erlang.run_test`) y confirma que en TODOS:
   - `initial_code` compila/corre sin errores de sintaxis y falla el 100% de las pruebas.
   - `correct_code` pasa el 100% de las pruebas.
3. No hagas commit ni push. Entrega un resumen breve de archivos creados, decisiones pedagógicas y resultados exactos de validación y pruebas.
```
