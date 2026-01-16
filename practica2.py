import os

def suma(num1,num2):
    suma = num1 + num2
    return suma

def resta(num1,num2):
    resta = num1 - num2
    return resta

def multiplicacion(num1,num2):
    multiplicacion = num1 * num2
    return multiplicacion

def division(num1,num2):
    division = num1 / num2
    return division


def main():
    print("Menu")
    print("1- Suma")
    print("2- Resta")
    print("3- Multiplicacion")
    print("4- Division")
    print("5- Salir")
    opcion = int(input("¿Que operacion desea realizar?: "))

    if opcion == 5:
        print("Cerrando programa.....")
        exit()
    
    num1 = int(input("Ingrese un numero: "))
    num2 = int(input("Ingrese un numero: "))

    if opcion == 1:
        resultado = suma(num1,num2)
        print("El resultado de la suma es: ", resultado)
        print(os.system("pause"))
        print(os.system("cls"))
        main()
    
    if opcion == 2:
        resultado = resta(num1,num2)
        print("El resultado de la resta es: ", resultado)
        print(os.system("pause"))
        print(os.system("cls"))
        main()
    
    if opcion == 3:
        resultado = multiplicacion(num1,num2)
        print("El resultado de la multiplicacion es: ", resultado)
        print(os.system("pause"))
        print(os.system("cls"))
        main()

    if opcion == 4:
        resultado = division(num1,num2)
        print("El resultado de la division es: ", resultado)
        print(os.system("pause"))
        print(os.system("cls"))
        main()
    
    else:
        print("Opcion no valida")
        main()

main()