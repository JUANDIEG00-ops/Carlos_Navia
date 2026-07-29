"""
04_break_continue.py

Uso de break y continue.
"""

print("===== BREAK =====")

for numero in range(1, 11):

    if numero == 5:
        print("Número encontrado.")
        break

    print(numero)

print("\n===== CONTINUE =====")

for numero in range(1, 11):

    if numero % 2 == 0:
        continue

    print("Número impar:", numero)

print("\n===== BUSCAR ELEMENTO =====")

numeros = [10, 20, 30, 40, 50]

buscar = 30

for numero in numeros:

    if numero == buscar:
        print("Elemento encontrado.")
        break

print("\n===== FILTRAR TEMPERATURAS =====")

temperaturas = [30, -5, 18, -2, 25, 0, 28]

for temperatura in temperaturas:

    if temperatura <= 0:
        continue

    print(temperatura)