num = int (input("Introduce un número de la tabla: "))
limite = int (input("Introduce el límite de la tabla: ")) 

for i in range(1, limite + 1): 
oper = num * i
print(f"{num} x {i} = {oper}") 