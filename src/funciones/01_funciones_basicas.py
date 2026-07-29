"""
01_funciones_basicas.py

Ejemplos básicos de funciones.
"""


def saludar():
    print("¡Hola, bienvenido al curso de Python!")


def calcular_area_rectangulo(base, altura):
    return base * altura


def es_par(numero):
    return numero % 2 == 0


def celsius_a_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Programa principal
saludar()

area = calcular_area_rectangulo(5, 8)
print("Área del rectángulo:", area)

numero = 10

if es_par(numero):
    print(numero, "es un número par.")
else:
    print(numero, "es un número impar.")

temperatura = celsius_a_fahrenheit(30)
print("30°C equivalen a", temperatura, "°F")