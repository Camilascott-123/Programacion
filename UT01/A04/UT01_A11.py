"""Conversiones de tipo y temperatura en Fahrenheit"""
#Línea     Predicción
#3          20
#4          7
#5          -7
#6          2.50
#7          "33"
#8          4
#9          6
#10         3.141
#11         2.5
#12         False
#13         7
#14         Error:ValueError

texto = input("Temperatura en ºC: ")
celsius = float(texto.replace(",", "."))
fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit)






