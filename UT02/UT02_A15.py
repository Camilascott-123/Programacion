"""Cajero automático simplificado."""


class SaldoInsuficienteError(Exception):
    """Se produce cuando no hay saldo suficiente para retirar."""


class ImporteNoValidoError(ValueError):
    """Se produce cuando el importe es cero o negativo."""


saldo = 100
continuar = True

while continuar:
    print("\n1. Ingresar 2. Retirar 3. Consultar saldo 0. Salir")
    opcion = input("Opción: ")

    match opcion:
        case "1":
            try:
                importe = float(input("Importe: ").replace(",", "."))

                if importe <= 0:
                    raise ImporteNoValidoError(
                        "el importe debe ser mayor que 0"
                    )

                saldo += importe
                print("Operación realizada")

            except ImporteNoValidoError as error:
                print("Importe no válido:", error)

            except ValueError:
                print("Error: el importe se escribe con cifras")

        case "2":
            try:
                importe = float(input("Importe: ").replace(",", "."))

                if importe <= 0:
                    raise ImporteNoValidoError(
                        "el importe debe ser mayor que 0"
                    )

                if importe > saldo:
                    saldo_texto = f"{saldo:.2f}".replace(".", ",")
                    raise SaldoInsuficienteError(
                        f"el saldo es {saldo_texto} €"
                    )

                saldo -= importe
                print("Operación realizada")

            except ImporteNoValidoError as error:
                print("Importe no válido:", error)

            except SaldoInsuficienteError as error:
                print("Saldo insuficiente:", error)

            except ValueError:
                print("Error: el importe se escribe con cifras")

        case "3":
            saldo_texto = f"{saldo:.2f}".replace(".", ",")
            print("Saldo:", saldo_texto, "€")

        case "0":
            print("Gracias por usar el cajero")
            continuar = False

        case _:
            print("Opción no válida")
