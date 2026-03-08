año = int(input("Escribe el año: "))
if año % 4 == 0:
    print("Es un año bisiesto")
    print("Febrero tiene 29 dias")
else:
    print("No es bisiesto")
    print("Febrero tiene 28 dias")