"""
04_return.py

Uso de return.
"""


def calcular_cuadrado(numero):
    return numero ** 2


def dividir(a, b):

    if b == 0:
        print("No es posible dividir entre cero.")
        return None

    return a / b


def estadisticas(lista):

    suma = sum(lista)
    promedio = suma / len(lista)
    minimo = min(lista)
    maximo = max(lista)

    return suma, promedio, minimo, maximo


print("Cuadrado:", calcular_cuadrado(9))

print("División:", dividir(20, 4))
print("División:", dividir(20, 0))

datos = [10, 20, 30, 40, 50]

suma, promedio, minimo, maximo = estadisticas(datos)

print("\nEstadísticas")

print("Suma:", suma)
print("Promedio:", promedio)
print("Mínimo:", minimo)
print("Máximo:", maximo)