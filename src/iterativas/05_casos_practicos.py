"""
05_casos_practicos.py

Casos prácticos utilizando ciclos.
"""

print("===== SUMA DE LOS PRIMEROS N NÚMEROS =====")

n = int(input("Ingrese un número: "))

suma = 0

for i in range(1, n + 1):
    suma += i

print("Resultado:", suma)

print("\n===== TABLA DE MULTIPLICAR =====")

numero = int(input("Ingrese un número: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

print("\n===== TRIÁNGULO =====")

altura = int(input("Ingrese la altura: "))

fila = 1

while fila <= altura:
    print("*" * fila)
    fila += 1

print("\n===== NÚMEROS PARES =====")

for numero in range(2, 21, 2):
    print(numero)

print("\n===== NÚMEROS PRIMOS ENTRE 1 Y 20 =====")

for numero in range(2, 21):

    es_primo = True

    for divisor in range(2, numero):

        if numero % divisor == 0:
            es_primo = False
            break

    if es_primo:
        print(numero)