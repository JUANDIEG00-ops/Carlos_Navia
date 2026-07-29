"""
01_for.py

Ejemplos del uso del ciclo for.
"""

print("===== RECORRER UNA LISTA =====")

frutas = ["Manzana", "Banana", "Pera", "Uva"]

for fruta in frutas:
    print(fruta)

print("\n===== RECORRER UNA CADENA =====")

mensaje = "Python"

for letra in mensaje:
    print(letra)

print("\n===== RECORRER UN DICCIONARIO =====")

usuario = {
    "Nombre": "Juan",
    "Edad": 22,
    "Ciudad": "Bogotá"
}

for clave, valor in usuario.items():
    print(f"{clave}: {valor}")

print("\n===== ENUMERATE =====")

nombres = ["Ana", "Carlos", "Laura"]

for indice, nombre in enumerate(nombres):
    print(indice, nombre)