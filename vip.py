usuario = input("Escribe el nombre de usuario: ")
clave = input("Escribe la clave: ")
if usuario == "admin" and clave == "1234":
    print("Acceso total. Bienvenido VIP")
else:
    print("Usuario o clave incorrecta. Acceso denegado")