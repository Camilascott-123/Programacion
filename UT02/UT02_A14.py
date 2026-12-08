"""Predice el orden de los mensajes (1)."""

#Predicción1
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento

# Predicción2
# Inverso de 4 = 0.25
# x no es una cifra
# El 0 no tiene inverso
# Fin

# Predicción3
# Inicio
# Valor no válido
# Bloque finally
# Fin del programa

print("Programa 1")
for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")

print("programa 2")
for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")

print("programa 3)
texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")