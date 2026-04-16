import random

# FUERZA BRUTA. Revisa  los posibles subarreglos.
def fuerza_bruta(arr):
    n = len(arr)
    pasos = 0
    mejor_suma = float('-inf')

    for i in range(n):
        suma = 0
        for j in range(i, n):
            pasos += 1
            suma += arr[j]
            if suma > mejor_suma:
                mejor_suma = suma

    return mejor_suma, pasos

# La funcion calcula la suma maxima que cruza por el medio
def cruce(arr, izq, mid, der, pasos):
    #Desde el medio se hace los siguiente:
    # Desde el medio va a la izquierda.
    suma_izq = float('-inf')
    suma = 0
    for i in range(mid, izq - 1, -1):
        pasos[0] += 1
        suma += arr[i]
        if suma > suma_izq:
            suma_izq = suma

    # Desde el medio se va a la derecha
    suma_der = float('-inf')
    suma = 0
    for j in range(mid + 1, der + 1):
        pasos[0] += 1
        suma += arr[j]
        if suma > suma_der:
            suma_der = suma

    return suma_izq + suma_der


# DIVIDE Y VENCERAS, parte el arreglo a la mitad progresivamente
def dyv(arr, izq, der, pasos):
    # caso base: solo un elemento
    if izq == der:
        pasos[0] += 1
        return arr[izq]

    mid = (izq + der) // 2

    izquierda = dyv(arr, izq, mid, pasos)
    derecha   = dyv(arr, mid + 1, der, pasos)
    en_medio  = cruce(arr, izq, mid, der, pasos)

    return max(izquierda, derecha, en_medio)

def divide_y_venceras(arr):
    pasos = [0]
    resultado = dyv(arr, 0, len(arr) - 1, pasos)
    return resultado, pasos[0]

# Prueba con los 3 tamaños distintos.
for tamanio in [100, 1000, 10000]:
    arreglo = [random.randint(-100, 100) for _ in range(tamanio)]

    suma_fb, pasos_fb   = fuerza_bruta(arreglo)
    suma_dyv, pasos_dyv = divide_y_venceras(arreglo)

    print(f"\ntamaño: {tamanio}")
    print(f"fuerza bruta  -> suma: {suma_fb}, pasos: {pasos_fb}")
    print(f"divide y venc -> suma: {suma_dyv}, pasos: {pasos_dyv}")

    if suma_fb == suma_dyv:
        print("La suma de ´fuerza bruta´ SI coincide con ´divide y venceras´.")
    else:
        print("La suma de ´fuerza bruta´ NO coincide con ´divide y venceras´.")