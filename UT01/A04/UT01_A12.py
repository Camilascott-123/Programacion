"""Cálculo de cuota mensual de un préstamo con el sistema de amortización francés"""

#Parte A
capital = 12000  #euros
interes_anual = 4.5 #Este es el porcentaje anual de interes
anios_hipoteca = 5

interes_mensual = interes_anual / 100 / 12 #Se calcula el interes_anual en procentaje dividiendo entre 100
cuotas_totales = anios_hipoteca * 12
cuota_mensual = capital * interes_mensual / (1 - (1 + interes_mensual) ** - cuotas_totales)
total_pago = cuota_mensual * cuotas_totales
print(cuota_mensual)
print(total_pago - capital)

#Parte B
"""Calcular el Area"""

base = 7 #centimetros
altura = 4 # centimetros, medida perpenticular a la base
area = base * altura / 2 # Se multiplica la base por la altura y
# se divide entre 2 porque es la formula para calcular el area
print(area)


