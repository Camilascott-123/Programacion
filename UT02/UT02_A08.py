"""Bucles con continue: predice la salida."""

#Predicción

# 1 3 5 7
# Total: 12
# Consonantes: 5

#Ejecutado:

# 1 3 5 7
#Total: 12
# Consonantes: 5

#Explicación
#Bucle 1
#Se utiliza el for n in range del 1 al 8 para que cuente los numeros del 1 al 7 y luego
#con la condión de que si son pares, es decir, su division con 2 es igual a 0, debe repetir el bucle hasta
#llegar a 7, mostrando los números que no esten dentro de la consición con continue.

#Bucle 2
#Se utiliza for in range del 1 al 6 para que cuente los números del 1 al 5, en este caso la condicion es que si
# el numero es 3 se repite el bucle y cuando no se cumpla la condición se suma 1 en la vuelta hasta llegar al 5

#Bucle 3
#Se utiliza for in para que dentro de la palbra "programa" lea las letras y luego tiene la condición de que si
#alguna de las letras es vocal "aeiou" repita el bucle,si no continua y se suma una "consonante", asi hasta leer toda la palabra


# Bucle 1
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

#Bucle 2
total = 0
for n in range(1, 6):
    if n == 3:
        continue
    total += n
print("Total:", total)

# Bucle 3
consonantes = 0
for letra in "programa":
    if letra in "aeiou":
        continue
    consonantes += 1
print("Consonantes:", consonantes)

