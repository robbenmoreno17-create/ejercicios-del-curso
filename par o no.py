seguir = "si"
while seguir == "si":
    numero = int(input("ingresa un numero entero: "))
    # uso de modulo y if else
    if numero % 2 == 0:
        print("el numero es par")
    else:
        print("el numero es impar")
    seguir = input("quieres probar otro numero si o no: ")