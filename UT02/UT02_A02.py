"""Precio de una entrada de cine"""

PRECIO_GENERAL = 9
PRECIO_REDUCIDO = 6
SUPLEMENTO = 1
DESCUENTO = 0.25

edad = int(input("Edad: "))

semana = int(input("Día de la semana (1 = lunes ... 7 = domingo):"))

if edad < 0 or semana < 1 or semana > 7 :
    print("Datos no válidos")
else:
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO
    else:
        precio = PRECIO_GENERAL

    if semana == 6 or semana == 7:
        if edad >= 12 and edad <= 64:
            precio = precio  + SUPLEMENTO

    if semana == 3:
        precio = precio * (1 - DESCUENTO)

precio_españa = str(precio).replace(".", ",")
print("Precio de la entrada:", precio_españa, "€")

