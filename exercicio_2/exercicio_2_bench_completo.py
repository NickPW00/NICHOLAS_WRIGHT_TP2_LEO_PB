import random
import time

caminho = "dados/numeros.txt"

def partition(arr):
    n = len(arr)
    comparisons = 0
    copies = 0

    p = random.randrange(n)
    arr[0], arr[p] = arr[p], arr[0]
    copies += 2
    pivot = arr[0]

    left = -1
    right = n
    while True:
        while True:
            left += 1
            comparisons += 1
            if arr[left] >= pivot:
                break

        while True:
            right -= 1
            comparisons += 1
            if arr[right] <= pivot:
                break

        if left >= right:
            break

        arr[left], arr[right] = arr[right], arr[left]
        copies += 2

    return right, comparisons, copies


def quicksort(arr, short=0):
    arr = list(arr)
    n = len(arr)
    comparisons = 0
    copies = n
    recursions = 1

    if n <= 1:
        return arr, comparisons, copies, recursions

    j, comp, cop = partition(arr)
    comparisons += comp
    copies += cop

    esquerda = arr[:j + 1]
    direita = arr[j + 1:]
    copies += n

    esquerda, comp_e, cop_e, rec_e = quicksort(esquerda, short)
    direita, comp_d, cop_d, rec_d = quicksort(direita, short)

    comparisons += comp_e + comp_d
    copies += cop_e + cop_d
    recursions += rec_e + rec_d

    return esquerda + direita, comparisons, copies, recursions


def partition_select(arr, left, right):
    copies = 0
    x = arr[right]
    i = left
    for j in range(left, right):
        if arr[j] <= x:
            arr[i], arr[j] = arr[j], arr[i]
            copies += 2
            i += 1
    arr[i], arr[right] = arr[right], arr[i]
    copies += 2
    return i, copies


def kthSmallest(arr, left, right, k):
    copies = 0
    recursions = 1

    if k > 0 and k <= right - left + 1:
        index, cop = partition_select(arr, left, right)
        copies += cop

        if index - left == k - 1:
            return arr[index], copies, recursions

        if index - left > k - 1:
            valor, cop_r, rec_r = kthSmallest(arr, left, index - 1, k)
        else:
            valor, cop_r, rec_r = kthSmallest(arr, index + 1, right, k - index + left - 1)

        copies += cop_r
        recursions += rec_r
        return valor, copies, recursions

    return None, copies, recursions


def extrair_numeros(caminho):
    with open(caminho, encoding="utf-8") as f:
        numeros_string = f.read()

    numeros = [int(i) for i in numeros_string.split()]
    return numeros

numeros = extrair_numeros(caminho)

quicksort(numeros)
inicio_1 = time.perf_counter()
list_sort, comparacoes_sort, copias_sort, recursoes_sort = quicksort(numeros)
numero_desejado_sort = list_sort[999]
total_1 = time.perf_counter() - inicio_1

print(f"QuickSort - Tempo:{total_1:.6f}s Recursoes:{recursoes_sort}, Num. encontrado:{numero_desejado_sort}, Coparacoes:{comparacoes_sort}") 

kthSmallest(numeros, 0, len(numeros) - 1, 1000)
inicio_2 = time.perf_counter()
numero_desejado_select, copias_sort, recursoes_sort = kthSmallest(numeros, 0, len(numeros) - 1, 1000)
total_2 = time.perf_counter() - inicio_2

print(f"QuickSelect - Tempo:{total_2:.6f}s Recursoes:{recursoes_sort}, Num. encontrado: {numero_desejado_select}")

speedup = total_2/total_1
print(f"Speedup QuickSelect em comparacao ao Quicksort: {speedup:.2f}")