"""
03_if_elif_else.py

Uso de if - elif - else.
"""

print("===== POSITIVO, NEGATIVO O CERO =====")

numero = int(input("Ingrese un número: "))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Es cero")

print("\n===== CALIFICACIONES =====")

nota = int(input("Ingrese la nota: "))

if nota >= 90:
    print("Sobresaliente")
elif nota >= 80:
    print("Notable")
elif nota >= 70:
    print("Aprobado")
else:
    print("Suspenso")

print("\n===== EDAD =====")

edad = int(input("Ingrese la edad: "))

if edad < 18:
    print("Menor de edad")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")

print("\n===== COLORES =====")

color = input("Ingrese un color: ").lower()

if color == "rojo":
    print("Color rojo")
elif color == "verde":
    print("Color verde")
elif color == "azul":
    print("Color azul")
else:
    print("Color no registrado")