"""División segura"""

try:
    numero_uno = float(input("Ingrese el primer número (dividendo):").replace(",", "."))
    numero_dos = float(input("Ingrese el segundo número (divisor):").replace(",", "."))

    cociente = numero_uno / numero_dos

except ValueError:
    print("Error: ecribe los números con cifras")

except ZeroDivisionError:
    print("El divisor no puede ser 0")

else:
    print(f"Cociente: {cociente:.2f}".replace(".",","))
finally:
    print("Operación terminada")