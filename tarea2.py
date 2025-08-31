n = int(input("Ingresa la cantidad de datos de tu arreglo: "))
A = []

for i in range(n):
    A.append(int(input(f"Ingrese el valor {i+1}: ")))

K = int(input("Ingresa el número objetivo K: "))

diccionario = {}
encontrado = False

for num in A:
    complemento = K - num
    if complemento in diccionario:
        print(f"¡Encontrado! {num} + {complemento} = {K}")
        encontrado = True
        break
    diccionario[num] = True

if not encontrado:
    print("No se encontró ningún par que sume", K)
