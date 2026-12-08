"""Menú de conversión de unidades"""

KM_MILLAS = 0.621371 # 1 km = 0,621371

MENU = ("1.Kilómetros a millas\n"
        "2.Millas a kilómetros\n"
        "3.ªC a ªF\n"
        "4.ªF a ªC\n"
        "0.Salir")

opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Opción:")

    match opcion:
        case "1":
            kilometros = input("Kilometros:")
            kilometros = float(kilometros.replace(",","."))
            millas_km = kilometros / KM_MILLAS
            print(f"{kilometros:.2f} km = {millas_km:.2f} millas")
        case "2":
            millas = input("Millas:")
            millas = float(millas.replace(",","."))
            km_millas = millas * KM_MILLAS
            print(f"{millas:.2f} millas = {km_millas:.2f} km")

        case "3":
            celsius = input("Cº:")
            celsius = float(celsius.replace(",","."))
            celsius_fahrenheit = (celsius * 1.8) + 32
            print(f"{celsius:.2f} celsius = {celsius_fahrenheit:.2f} Fahrenheit")
        case "4":
            fahrenheit = input("ºF:")
            fahrenheit = float(fahrenheit.replace(",","."))
            fahrenheit_celsius = (fahrenheit - 32) * 5 / 9
            print(f"{fahrenheit:.2f} fahrenheit = {fahrenheit_celsius:.2f} celsius")
        case "0":
            print("Fin del programa")
        case _:
            print("Opción no valida")


