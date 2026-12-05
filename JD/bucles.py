num = int (input("Introduce un número de la tabla: "))
limite = int (input("Introduce el límite de la tabla: ")) 

for i in range(1, limite + 1): 
oper = num * i
print(f"{num} x {i} = {oper}") validar = true 

while validar == true: 
    opcion = input("Ingresa una de las opciones (1,2,3,4,5): ")
    print("menu")
    print("1, suma")
    print("2, resta")
    print("3, multiplicacion")
    print("4, division")
    print("5, salir")
    opcion = int(input("Ingresa una de las opciones (1,2,3,4,5): ")) 
if opcion == 1:
    print ("esta sumando") 
    elif opcion == 2: 
        print ("estarestando")
        elif opcion == 3 
        print ("esta multiplicando")
        elif opcion == 4:
            print ("esta dividiendo")
        elif opcion == 5:
            validar = false 
            print ("gracias por usar el sistema")  
            else:
                print ("opcion no valida")  