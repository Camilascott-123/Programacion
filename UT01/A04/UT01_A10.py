"""Evaluación de expresiones y año bisiesto"""

#Parte A
print(5 + 3 * 2 ** 2) #Resultado = 17
print((5 + 3) * 2 ** 2) #Resultado = 32
print(17 // 5 * 5 + 17 % 5) #Resultado = 15
print(-9 // 4 and -9 % 4) #Resultado = -3
print(not 3 > 2 or 1 == 1.0) #Resultado = True
print(4 > 2 > 1) # Resultado = True
print("casa" < "Casa") #Resultado = False
print(3 > 2 and "a" in "hola" or 1 / 0 > 0) #Resultado = True
print(2 ** -1) #Resultado = -2

#Parte B
anio = 2026
es_bisiesto = anio % 4 == 0 and anio % 100 != 0 or anio % 400 == 0
print(es_bisiesto)



