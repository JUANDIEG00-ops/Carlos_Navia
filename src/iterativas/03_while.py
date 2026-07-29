"""
03_while.py

Ejemplos del ciclo while.
"""

print("===== CONTADOR =====")

contador = 1

while contador <= 5:
    print(contador)
    contador += 1

print("\n===== VALIDAR NÚMERO =====")

numero = ""

while not numero.isdigit():
    numero = input("Ingrese un número entero: ")

print("Número correcto:", numero)

print("\n===== FACTORIAL =====")

n = int(input("Ingrese un número: "))

factorial = 1

while n > 0:
    factorial *= n
    n -= 1

print("Factorial:", factorial)

print("\n===== WHILE TRUE =====")

while True:

    opcion = input("¿Desea continuar? (s/n): ").lower()

    if opcion == "n":
        print("Programa finalizado.")
        break

    elif opcion == "s":
        print("Continuando...")

    else:
        print("Opción inválida.")