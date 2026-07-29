"""
04_match_case.py

Ejemplos usando match-case.
Compatible con Python 3.10 o superior.
"""

print("===== FRUTAS =====")

fruta = input("Ingrese una fruta: ").lower()

match fruta:
    case "manzana":
        print("La fruta es una manzana.")
    case "naranja":
        print("La fruta es una naranja.")
    case "platano" | "plátano":
        print("La fruta es un plátano.")
    case _:
        print("Fruta desconocida.")

print("\n===== CLASIFICACIÓN DE EDAD =====")

edad = int(input("Ingrese una edad: "))

match edad:
    case e if e < 18:
        print("Menor de edad")
    case e if e < 65:
        print("Adulto")
    case _:
        print("Adulto mayor")

print("\n===== COORDENADAS =====")

punto = (0, 5)

match punto:
    case (0, 0):
        print("Origen")
    case (0, y):
        print(f"Eje Y: {y}")
    case (x, 0):
        print(f"Eje X: {x}")
    case (x, y):
        print(f"Punto ({x}, {y})")