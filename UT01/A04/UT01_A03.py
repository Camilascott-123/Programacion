#Tabla de traza (Predicción)
#linea 1/ minima/ maxima/ media/ amplitud/
#   1       12      x       x       x
#   2       12      27      x       x
#   3       12      27      19.5    X
#   4       12      27      19.5    15
#   5       12      30      19.5    15
#   6       12      30      19.5    18
#   7       12      30       19.5    18
#Salida= Media:19.5 Amplitud:18

minima = 12
maxima = 27
media = (minima + maxima) / 2
amplitud = maxima - minima
maxima = maxima + 3
amplitud = maxima - minima
print("Media:", media, "Amplitud:", amplitud)

#Tabla de traza
#linea 1/ minima/ maxima/ media/ amplitud/
#   1       12      x       x       x
#   2       12      27      x       x
#   3       12      27      19.5    X
#   4       12      27      19.5    15
#   5       12      30      19.5    15
#   6       12      30      19.5    18
#   7       12      30       19.5    18

#La media no cambia porque el valor final de la maxima (30) se establecio despues de establecer el valor de media con maxima (27)

