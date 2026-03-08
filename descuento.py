total = float(input("Escribe cuanto gastaste en total: "))

if total > 100:
    descuento = total * 0.15
    total_final = total - descuento
    print("Felicidades! Tienes un descuento del 15 por ciento")
    print("El nuevo total a pagar es:")
    print(total_final)
else:
    print("No hay descuento para esta compra")
    print("El total a pagar es:")
    print(total)