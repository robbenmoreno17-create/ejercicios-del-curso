destino = int(input("Escribe 1 si es nacional o 2 si es internacional: "))
peso = float(input("Cuantos kilos pesa el paquete: "))
if destino == 1:
    precio = peso * 5
    print("El costo del envio nacional es:")
    print(precio)
elif destino == 2:
    precio = peso * 15
    print("El costo del envio internacional es:")
    print(precio)
else:
    print("Opcion de destino no valida")