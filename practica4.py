"""
Pedir al usuario que ingrese 20 numeros repetidos y sin repetir los almacene en una lista y luego muestre la lista ordenada
de menor a mayor, tambien nos diga cuantos son repetidos y cuantas veces se repitieron separarlos entre pares e impares

[*numeros*]

5-2
2-3
3-3
pares
impares
"""

c = 0
lista = []

while c < 20:
    numero = int(input("Ingrese un numero: "))
    lista.append(numero)
    c += 1

lista.sort()
print(lista)

repetidos = []
contador = []

i = 0
while i < len(lista):
    veces = lista.count(lista[i])
    if veces > 1 and lista[i] not in repetidos:
        repetidos.append(lista[i])
        contador.append(veces)
    i += 1

i = 0
while i < len(repetidos):
    print(repetidos[i], "-", contador[i])
    i += 1

pares = []
impares = []

i = 0
while i < len(lista):
    if lista[i] % 2 == 0:
        pares.append(lista[i])
    else:
        impares.append(lista[i])
    i += 1

print("Pares:")
print(pares)

print("Impares:")
print(impares)
