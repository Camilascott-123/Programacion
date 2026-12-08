"""Números primos y suma de dígitos"""

#PARTE A

numero_usuario = int(input("Primos hasta: "))

for numero in range(2, numero_usuario + 1):
    numero_primo = True

    for divisor in range(2, numero):
        if numero % divisor == 0:
            numero_primo = False
            break

    if numero_primo:
        print(numero, end=" ")

print()

# Parte B:

numero = int(input("Número entero positivo: "))

cifras = 0
suma = 0

while numero > 0:
    cifra = numero % 10
    suma += cifra
    cifras += 1
    numero = numero // 10

print(f"El número tiene {cifras} cifras, que suman {suma}")


