"""Calcula el precio final de un producto con descuento."""

Precio_Base = 80
porcentaje_descuento = 15
descuento_1 = Precio_Base * porcentaje_descuento / 100
precio_final = Precio_Base - descuento_1
resultado = precio_final
print("Precio final:", resultado)

#Identificador		Clasificacion					Motivo
#precio_final		valido y adecuado				Esta en snake_case
#PrecioFinal		valido pero desaconsejado		No sigue la convencion de Phyton
#_contador			valido							Porque se puede utilizar guion bajo
#total$				no valido						Porque no se debe utilizar simbolos
#importe total		no valido						Contiene un espacio
#for				no valido						Porque es una palabra reservada
#For				valido pero desaconsejado		Porque Phyton distigue mayusculas y minusculas, pero se parece mucho a la palabra reservada
#1en				no valido						Porque contiene un numero al inicio
#anio_nacimiento	valido y adecuado				Porque esta en snake_case y cambia la ñ (no valida) por n
#x1					valido pero desaconsejado       No indica que contiene
#nombre-alumno      no valido						Porque el guion en Phyton es el operador de resta
#MAX_ALUMNOS		valido y adecuado               Usa mayusculas por lo que representa una constante y estan en snake_case
