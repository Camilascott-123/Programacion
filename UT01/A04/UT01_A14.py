"""Factura alineada en formato europeo"""

concepto_portatil = "Portatil"
uds_portatil = 1
precio_portatil = 849.00
importe_portatil = uds_portatil * precio_portatil


concepto_raton = "Ratón"
uds_raton = 2
precio_raton = 19.95
importe_raton = uds_raton * precio_raton

concepto_monitor = "Monitor"
uds_monitor = 2
precio_monitor = 189.90
importe_monitor = uds_monitor * precio_monitor

base_imponible = importe_portatil + importe_raton + importe_monitor

IVA = base_imponible * (21/100)

total = base_imponible + IVA

print(f"{' TICKET ':-^40}")
print(f"{'Concepto':<10}{'Uds.':>10}{'Precio':>10}{'Importe':>10}")
print("-" * 40)


europeo_precio_portatil = f"{precio_portatil:>8}".replace(".", ",")

europeo_importe_portatil = f"{importe_portatil:>6}".replace(".", ",")

print(f"{'Portátil':<10}{'1':>10}", europeo_precio_portatil, "€", europeo_importe_portatil, "€")

europeo_precio_raton = f"{precio_raton:>8}".replace(".", ",")

europeo_importe_raton = f"{importe_raton:>6}".replace(".", ".")

print(f"{'Ratón':<10}{'2':>10}", europeo_precio_raton, "€", europeo_importe_raton, "€")

europeo



