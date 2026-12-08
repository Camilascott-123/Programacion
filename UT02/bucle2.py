"""Muestra el menor divisor mayor que 1 de un número."""

numero = int(input("Número (mayor que 1): "))
for divisor in range(2, numero + 1):
    if numero % divisor == 0:
    print("Menor divisor:", divisor)
    break

#Correccion

numero = int(input("Número (mayor que 1): "))

encontrado = False

for divisor in range(2, numero + 1):
    if numero % divisor == 0 and not encontrado:
        print("Menor divisor:", divisor)
        encontrado = True


