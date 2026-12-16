# Guía de Estilo Editorial para Protoboard (`es-MX`)

Esta guía establece el tono, la estructura pedagógica y los criterios de redacción para todo el contenido de Protoboard (lecturas, quizzes, enunciados de ejercicios y pistas), ya sea escrito por autores humanos o asistido por LLMs/agentes.

Está basada en la guía de estilo docente universitaria en español de México: equilibrio entre **rigor técnico** y **cercanía en el aula**.

---

## 1. Audiencia y contexto cultural

- **Público objetivo:** estudiantes universitarios de ingeniería y ciencias de la computación (muchos con experiencia previa en lenguajes como C#, Java, C++ o Python).
- **Idioma:** español de México (`es-MX`) con ortografía completa (acentos, eñes, signos `¿` y `¡`).
- **Naturalidad cultural:** evita modismos de España (nada de *ordenador*, *fichero*, *vosotros*, *coger*, *parejas de clave y valor*) y evita usar escenarios artificiales o ambiguos en México (por ejemplo, llamar simplemente *"feria"* a un evento escolar de talleres). Prefiere contextos claros de ingeniería, cursos universitarios, datos reales, sistemas de inventario, calificaciones, videojuegos simples o APIs.
- **Términos técnicos en inglés:** aceptables cuando son estándar en la industria (*slicing*, *pattern matching*, *hash*, *bug*, *callback*, *framework*), presentándolos en cursiva la primera vez si conviene y acompañándolos de una explicación clara en español.

---

## 2. Voz y tono docente

Distingue siempre entre **definiciones formales** y **guía al lector**:

- **Definiciones y propiedades técnicas → voz impersonal o pasiva refleja:**
  - *"Un diccionario se define como una colección mutable que asocia llaves únicas con valores."*
  - *"En esta sección se analiza el comportamiento de los constructores en herencia."*
- **Guía pedagógica y advertencias → cercanía moderada en segunda persona:**
  - *"Toma en cuenta que las listas no pueden usarse como llaves porque son mutables."*
  - *"Recuerda que en Python el índice final del slicing se excluye."*
  - *"No olvides validar los casos borde antes de enviar tu solución."*
- **Transiciones y resúmenes → pronombre "nosotros" bienvenido:**
  - *"Como vimos en la sección anterior…"*
  - *"A partir de aquí exploraremos…"*
  - *"Con base en lo visto hasta ahora, podemos comparar…"*
- **Elección de verbos y referencias previas:** alterna formulaciones claras (*presentar, describir, plantear, analizar, considerar*; *"Como se explicó previamente…"*, *"En la sección anterior…"*, *"Este resultado nos permite…"*).

---

## 3. Reglas de claridad (qué hacer y qué evitar)

### Sí hacer
- **Prosa fluida:** conecta las ideas en párrafos completos que expliquen *por qué* existe cada mecanismo y *cuándo* conviene usarlo (comparar brevemente contra C#/Java cuando ayude a fijar el modelo mental).
- **Explicar antes del código:** introduce siempre el concepto o la pregunta antes de soltar un bloque de código, y después explica qué ocurre línea por línea o qué devuelve cada expresión.
- **Ejemplos abundantes con salidas visibles:** muestra la salida esperada con comentarios (`# -> [20, 30]`) o en formato interactivo (`>>>`), e incluye al menos un **contraejemplo o error común comentado** (`# KeyError`, `# TypeError`, `# MatchError`, error de compilación).
- **Tablas comparativas o diagramas:** cuando hay dos conceptos fáciles de confundir (ej. lista vs. tupla, `sort()` vs. `sorted()`, Elixir vs. Erlang, `: this` vs. `: base`), incluye una tabla corta en Markdown o un diagrama Mermaid.

### Evitar explícitamente
- **Estilo telegráfico:** cadenas de 4 o 5 oraciones cortas desconectadas (*"Los corchetes producen error. Con get eliges el valor. La consulta no cambia nada. El operador in busca llaves."*).
- **Verbos torpes o calcos del inglés:** evitar *"producen un error"* (usa *"lanza `KeyError`"* o *"arroja una excepción"*), *"parejas de clave y valor"* (usa *"pares llave-valor"* o *"pares clave-valor"*).
- **Cuentos infantiles o analogías forzadas** que distraen del concepto técnico.
- **Repetir `# Título` al inicio** de `content.md` o `instructions.md` (el título principal viene de `activity.yml`).

---

## 4. Estructura recomendada por tipo de actividad

### Lectura (`type: text`, `content.md`)
1. **Párrafo introductorio breve** (2–4 líneas): por qué importa el tema y qué problema resuelve.
2. **3 a 5 secciones numeradas (`## 1. ...`, `## 2. ...`)** progresivas: intuición → definición precisa → ejemplos comentados con salida → error común o caso borde.
3. **Al menos una tabla comparativa** o bloque de contraste entre alternativas.
4. **Cierre `## Resumen`** con 3–4 viñetas accionables.

### Ejercicio de programación (`type: prog`, `instructions.md` + `hints.md`)
1. **Contexto conciso** (2–3 líneas): qué problema práctico resuelve el módulo/clase/funciones.
2. **Tareas numeradas (`## 1. ...`, `## 2. ...`, `## 3. ...`)** o especificación detallada de firmas, parámetros, valores de retorno y restricciones (ej. no mutar la entrada, excepciones esperadas).
3. **Mínimo 3–4 ejemplos de entrada/salida** cubriendo casos normales **y casos borde** explícitos (colección vacía, cero/negativos, elementos ausentes, mayúsculas/minúsculas).
4. **`hints.md` con 3 pistas progresivas (`## Pista 1`, `## Pista 2`, `## Pista 3`)** que orienten sin regalar la solución completa en la primera pista.

### Quiz (`type: quiz`, `activity.yml`)
- 4 o más preguntas que combinen `simpleChoice` (opción única), `choiceInteraction` (opción múltiple) y `textEntryInteraction` (respuesta corta exacta), con `satisfied_at_least: 3`.
- Cada pregunta debe incluir `hints` útiles y `answer_text` que explique *por qué* esa es la respuesta correcta.

---

## 5. Adaptación desde libros o apuntes propios

Cuando una ruta se construya a partir de capítulos de un libro o apuntes existentes:
- Conserva el rigor técnico, los ejemplos relevantes y las comparaciones con otros lenguajes del material fuente.
- Divide el capítulo en lecturas autocontenidas de ~8–12 minutos (evita volcar un capítulo entero de 1,000 líneas en una sola actividad).
- Corrige erratas menores al pasar a Markdown y registra la procedencia en `source:` y `adaptation:` dentro de `activity.yml`.
- Alinea el quiz y los ejercicios de programación exactamente a los conceptos explicados en esas lecturas.
