
a = input("ingresa un numero: ")
b = int(input("ingresa el numero de las veces que va a ser sumado: "))
c = 1
respuesta = int(a)

while c<b:
    respuesta += int(a)
    c = c+1

print("La respuesta es: ", respuesta)
print(c)