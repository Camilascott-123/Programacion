"""Adivina el número"""

import random


MAX_INTENTOS = 7

numero_secreto = random.randint(1,100)

intentos = 0
acertado = False

print("He pensado en un número del 1 al 100.")

while intentos < MAX_INTENTOS and not acertado:
    intentos += 1
    numero_usuario = int(input(f"Intento {intentos}: "))
    if numero_usuario == numero_secreto:
        acertado = True
        print(f"¡Acertado en {intentos} intentos!")
    elif numero_usuario < numero_secreto:
        print("Es mayor.")
    else:
        print("Es menor.")

if not acertado:
    print(f"Se han agotado los {MAX_INTENTOS} intentos. El número era {numero_secreto}.")