"""Mayor de tres números y paridad"""

#Parte A

numero_uno = int(input("Primer número: "))
numero_dos = int(input("Segundo número: "))
numero_tres = int(input("Tercer número: "))

if numero_uno >= numero_dos and numero_uno >= numero_tres:
    mayor = numero_uno
elif numero_dos >= numero_uno and numero_dos >= numero_tres:
    mayor = numero_dos
else:
    mayor = numero_tres
print("El mayor es:", mayor)

#Parte B

if mayor % 2 != 0:
    print(mayor, "es impar")
else:
    print(mayor, "es par")

print("Comprobando si es múltiplo de 5...")

if mayor % 5 == 0:
    print(mayor, "es múltiplo de 5")





