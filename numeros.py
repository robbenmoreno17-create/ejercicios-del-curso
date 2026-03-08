n1 = float(input("Escribe el primer numero: "))
n2 = float(input("Escribe el segundo numero: "))
n3 = float(input("Escribe el tercer numero: "))
if n1 > n2:
    if n1 > n3:
        print("El rey es el primer numero")
    else:
        print("El rey es el tercer numero")
else:
    if n2 > n3:
        print("El rey es el segundo numero")
    else:
        print("El rey es el tercer numero")