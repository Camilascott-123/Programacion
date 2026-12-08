"""Desglose de una cantidad de segundos"""

segundos_totales = 86399
horas_segundos = segundos_totales // 3600
segundos_horas = segundos_totales % 3600
minutos_horas = segundos_horas // 60
segundos_restantes = segundos_horas % 60

print(segundos_totales, "segundos son ", horas_segundos, "h",
      minutos_horas, "min", segundos_restantes, "s")

# 59 segundos son  0 h 0 min 59 s
# 3600 segundos son  1 h 0 min 0 s
# 86399 segundos son  23 h 59 min 59 s

segundos_totales = 200000
dias_segundos = segundos_totales // 86_400
segundos_dias = segundos_totales % 86_400
horas_segundos = segundos_totales // 3600
segundos_horas = segundos_totales % 3600
minutos_horas = segundos_horas // 60
segundos_restantes = segundos_horas % 60

print(segundos_totales, "segundos son ", dias_segundos, "d", horas_segundos, "h",
      minutos_horas, "min", segundos_restantes, "s")

# 200000 segundos son  2 d 55 h 33 min 20 s



