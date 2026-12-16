# Guía de Contribución (`CONTRIBUTING.md`)

¡Gracias por contribuir contenido educativo abierto para Protoboard! Seguimos un flujo de revisión por **Pull Request** similar al de *Microsoft Learn* y *Exercism*.

## Antes de empezar

1. Lee [`docs/SPEC.md`](./docs/SPEC.md) (estándar técnico de `activity.yml`, `route.yml` y `manifest.yml`).
2. Lee [`docs/STYLE_GUIDE.md`](./docs/STYLE_GUIDE.md) (tono universitario `es-MX`, estructura pedagógica y criterios de claridad).
3. **Reutiliza antes de duplicar:** revisa si ya existe una actividad en `activities/` que cubra el concepto antes de crear una nueva.

## Cómo contribuir una actividad o ruta

1. Crea una rama descriptiva desde `main`, por ejemplo:
   ```bash
   git checkout -b content/python-diccionarios
   ```
2. Agrega tus carpetas de actividad en `activities/<coleccion>/` y/o tu ruta en `routes/<ruta>.yml`.
   - Si agregaste una colección nueva, inclúyela en `manifest.yml`.
   - Usa `status: draft` mientras esté en revisión; si participó IA, registra `ai_generation` con `human_reviewed: false`.
3. Ejecuta el validador local antes de subir:
   ```bash
   python3 scripts/validate.py --run-tests
   ```
4. Sube tu rama y abre un **Pull Request** completando el checklist de la plantilla.

## Criterios de revisión editorial

Para aprobar un Pull Request, un *maintainer* verificará:

- **CI en verde:** `validate-content.yml` pasa con **0 errores** y todos los ejercicios (`initial_code` falla, `correct_code` pasa al 100%).
- **Calidad pedagógica:** prosa fluida en español de México, explicación antes del código, ejemplos suficientes con casos borde y tono acorde a `docs/STYLE_GUIDE.md`.
- **Licencia y atribución OER:** licencia válida (`CC BY-SA 4.0`, `CC BY 4.0`, `MIT`, etc.), atribución clara cuando es adaptación de una fuente externa y registro honesto de asistencia de IA.
- **Cierre de revisión:** una vez aprobada la revisión humana, se marca `human_reviewed: true` (y `status: published` cuando esté lista para aparecer en el catálogo público) antes de hacer merge a `main`.
