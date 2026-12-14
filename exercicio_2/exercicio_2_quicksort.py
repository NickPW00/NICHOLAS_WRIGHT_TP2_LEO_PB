import random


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
