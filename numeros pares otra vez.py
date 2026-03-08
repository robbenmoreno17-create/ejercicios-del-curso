numeros_usuario = []
lista_pares = []
cantidad = 5
print("vamos a pedirte 5 numeros")
for i in range(cantidad):
    valor = int(input("ingresa un numero entero: "))
    numeros_usuario.append(valor)
for n in numeros_usuario:
    if n % 2 == 0:
        lista_pares.append(n)
print("esta es tu lista original")
print(numeros_usuario)
print("estos son los numeros pares que encontramos")
print(lista_pares)