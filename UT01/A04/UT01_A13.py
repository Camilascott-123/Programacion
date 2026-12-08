"""Datos de un estudiante"""

texto_nombre = input("Nombre: ")
texto_edad = input("Edad: ")
cumpleanios = int(texto_edad) + 1
texto_nota1 = float(input("Nota 1: ").replace(",", "."))
texto_nota2 = float(input("Nota 2: ").replace(",", "."))
texto_nota3 = float(input("Nota 3: ").replace(",","."))
nota_media = (texto_nota1 + texto_nota2 + texto_nota3) /3
print("Hola,", texto_nombre + ".", "El año que viene tendrás", cumpleanios, ".",
      "Tu nota media es", nota_media, sep=" ")





