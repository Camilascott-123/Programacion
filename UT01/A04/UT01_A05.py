'''Comprueba el tipo de distintos valores y expresiones.'''

# Parte A: Valores
print(type(17))       #Predicción: <class 'int'>
print(type(-3.0))     #Predicción: <class 'float'>
print(type("17"))     #Predicción: <class 'str'>
print(type('False'))  #Predicción: <class 'str'>
print(type(False))    #Predicción: <class 'bool'>
print(type(None))     #Predicción: <class 'NoneType'>
print(type(1e3))      #Predicción: <class 'float'>
print(type(""))       #Predicción: <class 'str'>
print(type(0))        #Predicción: <class 'int'>
print(type(2_500))    #Predicción: <class 'int'>

#C:\Users\camil\PycharmProjects\programacion\.venv\Scripts\python.exe C:\Users\camil\PycharmProjects\programacion\UT01\UT01_A05.py
#<class 'int'>
#<class 'float'>
#<class 'str'>
#<class 'str'>
#<class 'bool'>
#<class 'NoneType'>
#<class 'float'>
#<class 'str'>
#<class 'int'>
#<class 'int'>

#Process finished with exit code 0

# Parte B: Expresiones
print(type(7 + 2), "Resultado:", 7 + 2)
#Predicción tipo de dato: <class 'int'> Resultado: 9

print(type(7 + 2.0), "Resultado:", 7 + 2.0)
#Predicción tipo de dato: <class 'float'> Resultado: 9.0

print(type(8 / 2), "Resultado:", 8 / 2)
#Predicción tipo de dato: <class 'float'> Resultado: 4

print(type("7" + "2"), "Resultado:", "7" + "2")
#Predicción tipo de dato: <class 'str'> Resultado: 72

print(type(3 * 1.5), "Resultado:", 3 * 1.5)
#Predicción tipo de dato: <class 'float'> Resultado: 4.5

print(type(True + 1), "Resultado:", True + 1)
#Predicción tipo de dato: <class 'int'> Resultado: 1

#print(type("7" + 2)), "Resultado:", "7" + 2)     #Predicción: TypeError: can only concatenate str (not "int") to str (No se puede concatenar texto con numero entero)

#C:\Users\camil\PycharmProjects\programacion\.venv\Scripts\python.exe C:\Users\camil\PycharmProjects\programacion\UT01\UT01_A05.py
#<class 'int'> Resultado: 9
#<class 'float'> Resultado: 9.0
#<class 'float'> Resultado: 4.0
#<class 'str'> Resultado: 72
#<class 'float'> Resultado: 4.5
#<class 'int'> Resultado: 2

#Process finished with exit code 0