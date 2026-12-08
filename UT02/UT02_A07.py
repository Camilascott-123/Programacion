"""Triángulo de asteriscos y tablas de multiplicar"""

#PARTE A

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for columna in range(fila):
        print("*", end="")
    print()

#PARTE B

for tabla in range(1, 11):
    print(f"Tabla del {tabla}")

    for multiplicador in range(1, 11):
        print(f"{tabla} x {multiplicador} = {tabla * multiplicador}")

    print()