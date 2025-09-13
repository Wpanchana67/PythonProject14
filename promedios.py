# Función para calcular la temperatura promedio de varias ciudades
def calcular_promedios(temperaturas):
    """
    Calcula la temperatura promedio de cada ciudad.

    Parámetros:
    temperaturas (dict): Un diccionario donde la clave es el nombre de la ciudad
                         y el valor es una lista con las temperaturas semanales.

    Retorna:
    dict: Un diccionario con el promedio de temperatura por ciudad.
    """
    promedios = {}
    for ciudad, datos in temperaturas.items():
        promedio = sum(datos) / len(datos)
        promedios[ciudad] = promedio
    return promedios


# Ejemplo de uso con 3 ciudades y 4 semanas
datos_temperaturas = {
    "Quito": [18, 19, 20, 21],
    "Guayaquil": [28, 30, 29, 31],
    "Cuenca": [15, 16, 14, 15]
}

resultado = calcular_promedios(datos_temperaturas)

print("Temperaturas promedio por ciudad:")
for ciudad, promedio in resultado.items():
    print(f"{ciudad}: {promedio:.2f} °C")
