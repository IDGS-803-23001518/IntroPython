
"""Pedir un numero al usuario, mostrar la tabla de multiplicar del numero"""

num = int(input("Ingresa el numero"))
res = 0

for i in range(10):
    i += 1
    res = num * i
    print(num, " x ",i," = ",res)