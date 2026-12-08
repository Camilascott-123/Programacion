"""Pide la contraseña hasta que se escribe la correcta."""

CLAVE = "python26"

intentos = 0
while True:
    texto = input("Contraseña: ")
    intentos += 1
    if texto == CLAVE:
        break
print("Contraseña incorrecta")
print("Acceso concedido en el intento", intentos)


#Corrección

CLAVE = "python26"
intentos = 0
acertado = False

texto = input("Contraseña: ")

while texto != CLAVE and not acertado:
    print("Cotraseña incorrecta")
    intentos += 1
    texto = input("Contraseña: ")

print("Acceso concedido en el intento", intentos)



