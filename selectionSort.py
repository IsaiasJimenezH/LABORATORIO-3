import random
import sys
import time

"""
Selection Sort
Este algoritmo de ordenamiento funciona seleccionando el elemento más pequeño de la lista y colocándolo en la posición correcta.
Se repite este proceso para cada elemento de la lista hasta que toda la lista esté ordenada.
"""

datos = [random.randint(1, 100) for _ in range(20)]

print("Lista original:")
print(datos)

def selection_sort(lista):
    for i in range(len(lista) - 1):
        indice_menor = i

        for j in range(i + 1, len(lista)):
            if lista[j] < lista[indice_menor]:
                indice_menor = j

        if indice_menor != i:
            lista[i], lista[indice_menor] = (
                lista[indice_menor],
                lista[i],
            )

    return lista


lista = datos.copy()

"""
Ejercicio 8: Medicion de tiempos
Ejercicio 9: Comportamiento de los algoritmos segun condicion de entrada
"""

sys.setrecursionlimit(10000)

# ============================================================
# Algoritmos de ordenamiento
# ============================================================

def bubble_sort(lista):
    lista = lista.copy()
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista



def insertion_sort(lista):
    lista = lista.copy()
    for i in range(1, len(lista)):
        actual = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > actual:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = actual
    return lista


def merge_sort(lista):
    if len(lista) <= 1:
        return lista.copy()
    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio])
    derecha = merge_sort(lista[medio:])
    return _merge(izquierda, derecha)


def _merge(izq, der):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def quick_sort(lista):
    lista = lista.copy()
    _quick_sort(lista, 0, len(lista) - 1)
    return lista


def _quick_sort(lista, bajo, alto):
    if bajo < alto:
        p = _particionar(lista, bajo, alto)
        _quick_sort(lista, bajo, p - 1)
        _quick_sort(lista, p + 1, alto)


def _particionar(lista, bajo, alto):
    pivote = lista[alto]
    i = bajo - 1
    for j in range(bajo, alto):
        if lista[j] <= pivote:
            i += 1
            lista[i], lista[j] = lista[j], lista[i]
    lista[i + 1], lista[alto] = lista[alto], lista[i + 1]
    return i + 1


def heap_sort(lista):
    lista = lista.copy()
    n = len(lista)
    for i in range(n // 2 - 1, -1, -1):
        _heapify(lista, n, i)
    for i in range(n - 1, 0, -1):
        lista[0], lista[i] = lista[i], lista[0]
        _heapify(lista, i, 0)
    return lista


def _heapify(lista, n, i):
    mayor = i
    izq, der = 2 * i + 1, 2 * i + 2
    if izq < n and lista[izq] > lista[mayor]:
        mayor = izq
    if der < n and lista[der] > lista[mayor]:
        mayor = der
    if mayor != i:
        lista[i], lista[mayor] = lista[mayor], lista[i]
        _heapify(lista, n, mayor)


ALGORITMOS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}


def medir_tiempo(funcion, lista):
    inicio = time.perf_counter()
    funcion(lista)
    fin = time.perf_counter()
    return fin - inicio


# ============================================================
# Ejercicio 8: Medicion de tiempos (listas aleatorias)
# ============================================================

def ejercicio_8():
    tamanos = [100, 500, 1000, 5000]
    resultados = {nombre: {} for nombre in ALGORITMOS}

    for n in tamanos:
        datos = [random.randint(1, 100000) for _ in range(n)]
        for nombre, funcion in ALGORITMOS.items():
            tiempo = medir_tiempo(funcion, datos)
            resultados[nombre][n] = tiempo

    print("=" * 70)
    print("EJERCICIO 8 - Tiempos de ejecucion (segundos)")
    print("=" * 70)
    encabezado = f"{'Algoritmo':<16}" + "".join(f"{n:>12}" for n in tamanos)
    print(encabezado)
    for nombre in ALGORITMOS:
        fila = f"{nombre:<16}" + "".join(f"{resultados[nombre][n]:>12.6f}" for n in tamanos)
        print(fila)

    return resultados, tamanos


# ============================================================
# Ejercicio 9: Comportamiento segun condicion de entrada
# ============================================================

def ejercicio_9():
    n = 1000
    lista_aleatoria = random.sample(range(1, 10000), n)
    lista_ordenada = list(range(n))
    lista_invertida = list(range(n, 0, -1))

    casos = {
        "Aleatoria": lista_aleatoria,
        "Ordenada": lista_ordenada,
        "Invertida": lista_invertida,
    }

    resultados = {nombre: {} for nombre in ALGORITMOS}

    for caso, datos in casos.items():
        for nombre, funcion in ALGORITMOS.items():
            tiempo = medir_tiempo(funcion, datos)
            resultados[nombre][caso] = tiempo

    print()
    print("=" * 70)
    print("EJERCICIO 9 - Tiempos segun condicion de entrada, n=1000 (segundos)")
    print("=" * 70)
    encabezado = f"{'Algoritmo':<16}" + "".join(f"{c:>14}" for c in casos)
    print(encabezado)
    for nombre in ALGORITMOS:
        fila = f"{nombre:<16}" + "".join(f"{resultados[nombre][c]:>14.6f}" for c in casos)
        print(fila)

    return resultados, list(casos.keys())


if __name__ == "__main__":
    res8, tamanos = ejercicio_8()
    res9, casos = ejercicio_9()