"""
05_casos_practicos.py

Casos prácticos utilizando funciones.
"""


def calcular_descuento(precio, porcentaje):

    descuento = precio * (porcentaje / 100)

    return precio - descuento


def factorial(numero):

    resultado = 1

    for i in range(1, numero + 1):
        resultado *= i

    return resultado


def tabla_multiplicar(numero):

    print(f"\nTabla del {numero}")

    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def promedio(lista):

    return sum(lista) / len(lista)


# Programa principal

precio = float(input("Ingrese el precio del producto: "))
porcentaje = float(input("Ingrese el porcentaje de descuento: "))

print("Precio final:", calcular_descuento(precio, porcentaje))

numero = int(input("\nIngrese un número para calcular su factorial: "))

print("Factorial:", factorial(numero))

numero_tabla = int(input("\nIngrese un número para ver su tabla de multiplicar: "))

tabla_multiplicar(numero_tabla)

notas = [4.0, 3.8, 4.5, 5.0]

print("\nPromedio de notas:", promedio(notas))