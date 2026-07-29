"""
02_parametros_argumentos.py

Uso de parámetros y argumentos.
"""


def saludar(nombre, mensaje="Bienvenido"):
    print(f"Hola {nombre}. {mensaje}")


def calcular_precio(precio, iva):
    return precio + (precio * iva)


def crear_perfil(nombre, edad, ciudad="Bogotá"):
    print("\nPERFIL")
    print("Nombre:", nombre)
    print("Edad:", edad)
    print("Ciudad:", ciudad)


saludar("Juan")
saludar("Laura", "Qué bueno verte.")

precio = calcular_precio(100000, 0.19)

print("Precio final:", precio)

crear_perfil("Carlos", 25)
crear_perfil("Ana", 30, "Medellín")