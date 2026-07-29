"""
03_args_kwargs.py

Uso de *args y **kwargs.
"""


def sumar(*numeros):
    total = 0

    for numero in numeros:
        total += numero

    return total


def mostrar_informacion(**datos):

    print("\nInformación del usuario")

    for clave, valor in datos.items():
        print(f"{clave}: {valor}")


print("Suma 1:", sumar(5, 10))
print("Suma 2:", sumar(10, 20, 30))
print("Suma 3:", sumar(1, 2, 3, 4, 5))

mostrar_informacion(
    nombre="Juan",
    edad=22,
    ciudad="Bogotá",
    programa="Análisis y Desarrollo de Software"
)