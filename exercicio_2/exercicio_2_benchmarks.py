import time
from NICHOLAS_WRIGHT_TP2_LEO_PB.exercicio_2.exercicio_2_quickselect import kthSmallest
from NICHOLAS_WRIGHT_TP2_LEO_PB.exercicio_2.exercicio_2_quicksort import quicksort


caminho = "/home/wrignic01/Área de trabalho/TPS_LEO_PB/textos/numeros_2000.txt"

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

print(f"{total_1:.6f}s", recursoes_sort, comparacoes_sort, numero_desejado_sort) 

kthSmallest(numeros, 0, len(numeros) - 1, 1000)
inicio_2 = time.perf_counter()
numero_desejado_select, copias_sort, recursoes_sort = kthSmallest(numeros, 0, len(numeros) - 1, 1000)
total_2 = time.perf_counter() - inicio_2

print(f"{total_2:.6f}s" ,recursoes_sort, numero_desejado_select)