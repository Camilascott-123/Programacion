"""Presupuesto de vallado y césped de una parcela."""

#Parcela = 32.5
#print("Parcela de", 32.5, "x", 18, "metros")
#print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
#print("Césped:", 32.5 * 18 * 4.25, "euros")

#Parcela rectangular de 32,5 × 18 m: valla a 12,75 € por metro y césped a
# 4,25 € por metro cuadrado.

largo_parcela = 32.5
ancho_parcela = 18
area_parcela = largo_parcela * ancho_parcela
perimetro_parcela = (largo_parcela + ancho_parcela) * 2
precio_vallado = 12.75
precio_cesped = 4.25
coste_vallado = perimetro_parcela * precio_vallado
coste_cesped = area_parcela * precio_cesped

print("El area de la parcela es: ", area_parcela,"m^2")
print("El perimetro de la parcela es: ", perimetro_parcela,"m")
print("El coste del vallado es: ", coste_vallado, "euros")
print("El coste del cesped de la parcela es: ", coste_cesped , "euros")
print("El coste total es: ", coste_vallado + coste_cesped, "euros")