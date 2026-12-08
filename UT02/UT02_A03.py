"""Calculadora de cuatro operaciones"""

primer_numero = float(input("Primer número: ").replace(",", "."))
tipo_operacion = input("Operación (+ - x /): ").replace("x", "*")
segundo_numero = float(input("Segundo número: ").replace(",", "."))

match tipo_operacion:
    case "+":
        resultado = primer_numero + segundo_numero
    case "-":
        resultado = primer_numero - segundo_numero
    case "*":
        resultado = primer_numero * segundo_numero
    case "/":
        if segundo_numero == 0:
            resultado = None
            print("No se puede dividir entre 0")
        else:
            resultado = primer_numero / segundo_numero
    case _:
        resultado = None
        print("Operación no válida:", tipo_operacion)

if resultado is not None:
    #resultado = str(round(resultado, 2)).replace(",", ".")
    print("Resultado:", resultado)

