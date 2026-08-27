import random
import sys
import time

"""
Selection Sort
Este algoritmo de ordenamiento funciona seleccionando el elemento más pequeño de la lista y colocándolo en la posición correcta.
Se repite este proceso para cada elemento de la lista hasta que toda la lista esté ordenada.
"""

datos = [random.randint(1, 100) for _ in range(20)]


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

def medir_tiempo(datos):
    """Copia la lista, la ordena y devuelve el tiempo utilizado."""

    lista = datos.copy()

    inicio = time.perf_counter()
    lista_ordenada = selection_sort(lista)
    fin = time.perf_counter()

    tiempo = fin - inicio
    return lista_ordenada, tiempo

def ejercicio_8():
    """Mide el tiempo con listas de diferentes tamaños."""

    tamanos = [100, 500, 1000, 5000]
    resultados = []

    print("\nMEDICIÓN DE TIEMPOS")
    print("-" * 38)
    print(f"{'Algoritmo':<18}{'Tamaño':<10}{'Tiempo'}")
    print("-" * 38)

    for tamano in tamanos:
        datos = [
            random.randint(1, 10000)
            for _ in range(tamano)
        ]

        _, tiempo = medir_tiempo(datos)
        resultados.append(tiempo)

        print(
            f"{'Selection Sort':<18}"
            f"{tamano:<10}"
            f"{tiempo:.6f} s"
        )

    return resultados

def ejercicio_9():
    """Mide el tiempo según el orden inicial de los datos."""

    casos = {
        "Aleatoria": random.sample(
            range(1, 10000), 1000
        ),
        "Ordenada": list(range(1000)),
        "Invertida": list(range(1000, 0, -1)),
    }

    resultados = {}

    print("\nCOMPORTAMIENTO SEGÚN LOS DATOS")
    print("-" * 48)
    print(f"{'Algoritmo':<18}{'Tipo de lista':<16}{'Tiempo'}")
    print("-" * 48)

    for nombre, datos in casos.items():
        _, tiempo = medir_tiempo(datos)
        resultados[nombre] = tiempo

        print(
            f"{'Selection Sort':<18}"
            f"{nombre:<16}"
            f"{tiempo:.6f} s"
        )

    return resultados


if __name__ == "__main__":
    # Prueba inicial con 20 números
    datos = [
        random.randint(1, 100)
        for _ in range(20)
    ]

    print("Lista original:")
    print(datos)

    lista = datos.copy()
    lista_ordenada = selection_sort(lista)

    print("\nLista ordenada:")
    print(lista_ordenada)

    # Ejercicios solicitados
    ejercicio_8()
    ejercicio_9()