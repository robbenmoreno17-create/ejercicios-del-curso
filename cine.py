edad = int(input("Que edad tienes: "))
dinero = float(input("Cuanto dinero tienes: "))
if edad < 13:
    if dinero >= 10:
        print("Puedes ver una pelicula animada con cotufas")
    else:
        print("Puedes ver una pelicula animada pero sin caramelos")

elif edad < 18:
    if dinero >= 15:
        print("Puedes ver una de accion en pantalla grande")
    else:
        print("Puedes ver una de accion en sala normal")

else:
    if dinero >= 20:
        print("Puedes ver un estreno de terror en VIP")
    else:
        print("Puedes ver una de terror en sala normal")