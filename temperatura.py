# variables y bucle
continuar = "s"
while continuar == "s":
    celsius = float(input("ingresa los grados celsius: "))
    resultado = (celsius * 9/5) + 32
    print("la temperatura en fahrenheit es")
    print(resultado)
    continuar = input("quieres hacer otra conversion s o n: ")