# Protoboard Content Template

Plantilla oficial **Content-as-Code** para crear, revisar por Pull Request, validar en CI y publicar bibliotecas de actividades y rutas de aprendizaje en [Protoboard](https://github.com/mariosky/protoboard).

## Inicio rápido

1. Haz clic en **Use this template** en GitHub para crear tu propio repositorio de contenido.
2. Clona tu repositorio y revisa los ejemplos incluidos en `activities/ejemplo_python/` y `routes/ejemplo_ruta.yml`.
3. Crea nuevas actividades y rutas (manualmente o asistido por un agente usando [`docs/prompts/generate_complete_route.md`](./docs/prompts/generate_complete_route.md)).
4. Registra cada nueva colección en [`manifest.yml`](./manifest.yml).
5. Valida todo localmente antes de abrir un Pull Request:

```bash
pip install pyyaml
python3 scripts/validate.py --run-tests
```

## Estructura del repositorio

```text
.
├── manifest.yml                      # Colecciones y directorio de rutas activos
├── CONTRIBUTING.md                   # Flujo editorial, revisión por PR y licencias OER
├── docs/
│   ├── SPEC.md                       # Protoboard Content Spec v1
│   ├── STYLE_GUIDE.md                # Guía editorial es-MX
│   ├── *.schema.json                 # JSON Schemas oficiales
│   └── prompts/                      # Prompts listos para agentes/LLMs
├── activities/
│   └── ejemplo_python/               # Ejemplo mínimo funcional (text, quiz, prog)
├── routes/
│   └── ejemplo_ruta.yml              # Ejemplo mínimo de route.yml con reglas
├── scripts/
│   └── validate.py                   # Validador standalone (esquema + pruebas)
└── .github/
    ├── PULL_REQUEST_TEMPLATE.md      # Checklist editorial para PRs
    └── workflows/
        └── validate-content.yml      # CI automático en cada PR y push a main
```

## Flujo editorial (Pull Requests + Sincronización)

1. **Autoría (humana o asistida por IA):** crea una rama nueva, agrega tus actividades/rutas siguiendo `docs/SPEC.md` y `docs/STYLE_GUIDE.md`, y abre un **Pull Request** (con `human_reviewed: false` si participó IA).
2. **Validación automática (CI):** GitHub Actions valida YAML, esquemas, integridad referencial de URIs y ejecuta las pruebas de los ejercicios (`initial_code` debe fallar y `correct_code` pasar al 100%).
3. **Revisión editorial humana:** un *maintainer* revisa claridad pedagógica, ejemplos y licencia en el diff del PR, actualiza `human_reviewed: true` y `status: published`, y hace **Merge a `main`**.
4. **Sincronización con Protoboard:** en el servidor de Protoboard, un comando o `protoboard-sync.timer` sincroniza automáticamente `main`:

```bash
/opt/protoboard/deploy/scripts/sync_content.sh /opt/mi-contenido <usuario_autor> --if-changed
```

## Licencia

- Contenido educativo (lecturas, enunciados, pistas, quizzes y rutas): **CC BY-SA 4.0** (salvo que un `activity.yml` indique otra licencia OER compatible).
- Código fuente de ejemplos, pruebas y scripts: **MIT**.
