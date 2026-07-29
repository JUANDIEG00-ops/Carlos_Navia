"""
02_if_else.py

Ejemplos de estructuras if - else.
"""

print("===== MAYOR DE EDAD =====")

edad = int(input("Ingrese su edad: "))

if edad >= 18:
    print("Puede votar.")
else:
    print("Aún no puede votar.")

print("\n===== CONTRASEÑA =====")

contrasena = input("Ingrese la contraseña: ")

if contrasena == "secreta123":
    print("Acceso concedido.")
else:
    print("Contraseña incorrecta.")

print("\n===== PAR O IMPAR =====")

numero = int(input("Ingrese un número: "))

if numero % 2 == 0:
    print("El número es par.")
else:
    print("El número es impar.")

print("\n===== RETIRO BANCARIO =====")

saldo = 300
retiro = int(input("¿Cuánto desea retirar?: "))

if saldo >= retiro:
    saldo -= retiro
    print("Retiro exitoso.")
    print("Nuevo saldo:", saldo)
else:
    print("Fondos insuficientes.")
    print("Saldo actual:", saldo)