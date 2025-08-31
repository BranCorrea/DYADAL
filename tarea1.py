n = int(input("Ingresa la cantidad de datos de tu arreglo: "))
K = int(input("Número entero: "))
A = [0] * n


for i in range(n):
    A[i] = int(input(f"Ingrese el valor {i+1}: "))

print("Arreglo:", A)


encontrado = False

for q in range(n):
    for p in range(q + 1, n):
        if A[q] + A[p] == K:
            print(f"Encontrado: {A[q]} + {A[p]} = {K}")
            encontrado = True
            break  
    if encontrado:
        break  
5
    

    