total = 0.0
for i in range(3):
    nota = float(input("ingresa la nota del examen: "))
    total = total + nota
promedio = total / 3
print("tu promedio es")
print(promedio)

if promedio >= 60:
    print("aprobado")
else:
    print("reprobado")