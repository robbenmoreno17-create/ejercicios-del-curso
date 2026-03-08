peso = float(input("Escribe tu peso en kilos: "))
altura = float(input("Escribe tu altura en metros: "))
imc = peso / (altura * altura)
print("Tu indice de masa corporal es:")
print(imc)
if imc >= 18.5 and imc <= 24.9:
    print("Estas en un peso normal")
else:
    print("No estas en el rango de peso normal")