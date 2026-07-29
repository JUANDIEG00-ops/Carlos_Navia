"""
05_operadores_logicos.py

Uso de operadores lógicos.
"""

print("===== OPERADOR AND =====")

edad = int(input("Edad: "))
ingresos = float(input("Ingresos: "))

if edad >= 18 and ingresos >= 20000:
    print("Puede solicitar un crédito.")
else:
    print("No cumple los requisitos.")

print("\n===== OPERADOR OR =====")

dia = input("Ingrese el día: ").lower()

if dia == "sabado" or dia == "domingo":
    print("Es fin de semana.")
else:
    print("Es un día laboral.")

print("\n===== OPERADOR NOT =====")

usuario_activo = False

if not usuario_activo:
    print("El usuario está inactivo.")
else:
    print("Usuario activo.")

print("\n===== EJEMPLO COMBINADO =====")

usuario = "admin"
clave = "1234"

if usuario == "admin" and clave == "1234":
    print("Bienvenido administrador.")
else:
    print("Acceso denegado.")