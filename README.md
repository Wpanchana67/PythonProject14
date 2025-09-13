# Cálculo de Temperaturas Promedio

Este programa en Python permite calcular la temperatura promedio de varias ciudades en un período de tiempo determinado.

## Funcionalidad
- Define una función `calcular_promedios` que recibe un diccionario con las temperaturas semanales.
- Devuelve un diccionario con el promedio de cada ciudad.
- Ejemplo trabajado con 3 ciudades y 4 semanas.

## Ejemplo de uso
```python
datos_temperaturas = {
    "Quito": [18, 19, 20, 21],
    "Guayaquil": [28, 30, 29, 31],
    "Cuenca": [15, 16, 14, 15]
}

resultado = calcular_promedios(datos_temperaturas)
print(resultado)
