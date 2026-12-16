En esta lectura breve se presenta un ejemplo mínimo del formato recomendado para actividades de tipo `text` en Protoboard.

## 1. Definición y ejemplo

Una **función pura** se define como aquella que siempre devuelve el mismo resultado para las mismas entradas y no produce efectos secundarios observables fuera de ella.

```python
def doble(n):
    return n * 2

print(doble(4))   # -> 8
print(doble(-3))  # -> -6
```

Toma en cuenta que la función recibe `n` y devuelve el resultado con `return` en lugar de modificar variables globales.

## Resumen

- Las funciones puras son fáciles de probar con pruebas unitarias automáticas.
- Usa `return` para entregar resultados y evita mutar listas o diccionarios recibidos como argumentos.
