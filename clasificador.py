edad = int(input("Escribe la edad: "))
if edad < 12:
    print("Es un nino")
elif edad < 18:
    print("Es un adolescente")
elif edad < 65:
    print("Es un adulto")
else:
    print("Es un anciano")