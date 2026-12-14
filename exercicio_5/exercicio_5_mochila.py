import time

CAPACIDADE = 50
pesos   = [10, 20, 30, 5, 15, 25, 8, 12, 18, 7, 22, 3, 14, 9, 11, 6, 16, 4, 13, 19]
valores = [60, 100, 120, 30, 75, 90, 48, 64, 85, 35, 110, 15, 70, 50, 58, 33, 80, 22, 66, 95]
n = len(pesos)


# Parte A — Recursão pura
chamadas = 0

def recursiva(i, cap):
    global chamadas
    chamadas += 1
    if i == n or cap == 0:
        return 0
    sem_item = recursiva(i + 1, cap)
    if pesos[i] > cap:
        return sem_item
    com_item = valores[i] + recursiva(i + 1, cap - pesos[i])
    return max(sem_item, com_item)


# Parte B — Programação dinâmica (memorização)
memo = {}

def dinamica(i, cap):
    if i == n or cap == 0:
        return 0
    if (i, cap) in memo:
        return memo[(i, cap)]
    sem_item = dinamica(i + 1, cap)
    if pesos[i] > cap:
        resultado = sem_item
    else:
        com_item = valores[i] + dinamica(i + 1, cap - pesos[i])
        resultado = max(sem_item, com_item)
    memo[(i, cap)] = resultado
    return resultado


inicio = time.perf_counter()
valor_a = recursiva(0, CAPACIDADE)
tempo_a = time.perf_counter() - inicio

inicio = time.perf_counter()
valor_b = dinamica(0, CAPACIDADE)
tempo_b = time.perf_counter() - inicio

print("Parte A — Recursão")
print("Valor máximo:", valor_a)
print("Chamadas recursivas:", chamadas)
print(f"Tempo: {tempo_a * 1000:.3f} ms\n")

print("Parte B — Programação dinâmica")
print("Valor máximo:", valor_b)
print("Estados calculados:", len(memo))
print(f"Tempo: {tempo_b * 1000:.3f} ms")