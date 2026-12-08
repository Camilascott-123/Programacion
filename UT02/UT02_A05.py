"""Suma de números hasta un 0"""

MENSAJE = "Número (0 para terminar): "

numeros = 0
suma = 0
positivos = 0

numero = int(input(MENSAJE))

while numero != 0:
    numeros += 1
    suma += numero
    if numero > 0:
        positivos += 1
    numero = int(input(MENSAJE))

print("Números leídos:", numeros)
print("Suma:", suma)
print("Positivos:", positivos)

#Si el primer número es 0 se ejecuta el programa pero el bucle no se repite y los numeros leidos, suma y positivos son = o porque no hay nada que contar
