""" Suma de los pares y vocales de un texto"""

#PARTE A
n = int(input("n: "))

while n <= 0:
    print("Error: el número debe ser positivo.")
    n = int(input("n: "))

contador = 2
suma = 0

while contador <= n:
    suma = suma + contador
    contador = contador + 2

print("Suma de los pares (While):", suma)

suma = 0

for contador in range(2, n + 1, 2):
    suma = suma + contador

print("Suma de los pares (for):", suma)

#PARTE B
VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"
contador_vocales = 0

texto = input("Texto: ")

for letra in texto :
    if letra in VOCALES:
        contador_vocales = contador_vocales + 1

print("Vocales:", contador_vocales)

