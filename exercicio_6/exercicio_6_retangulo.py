import random
import time

def getMaxArea_inicial(arr):
    res = 0
    n = len(arr)
    
    for i in range(n):
        curr = arr[i]
        
        # Traverse left while we have a greater height bar
        j = i - 1
        while j >= 0 and arr[j] >= arr[i]:
            curr += arr[i]
            j -= 1
        
        # Traverse right while we have a greater height bar
        j = i + 1
        while j < n and arr[j] >= arr[i]:
            curr += arr[i]
            j += 1
        
        res = max(res, curr)
    
    return res


def getMaxArea_optimized(arr):
    n = len(arr)
    st = []
    res = 0
    
    for i in range(n):

        while st and arr[st[-1]] >= arr[i]:
            tp = st.pop()
            width = i if not st else i - st[-1] - 1
            res = max(res, arr[tp] * width)
        
        st.append(i)
    
    while st:
        tp = st.pop()
        width = n if not st else n - st[-1] - 1
        res = max(res, arr[tp] * width)
    
    return res


ranges_expected = [100, 1000, 10000, 100000]

if __name__ == "__main__":
    for i in ranges_expected:
        arr = [random.randint(1,9) for _ in range(i)]

        ini_ini = time.perf_counter()
        inicial = getMaxArea_inicial(arr)
        final_ini = time.perf_counter() - ini_ini


        ini_optz = time.perf_counter()
        otimizado = getMaxArea_optimized(arr)
        final_optz = time.perf_counter() - ini_optz

        diferenca = final_ini/final_optz
        
        print(f"Barras: {i} - Sol.Inicial: {final_ini:.6f}s - Sol.Otimizada: {final_optz:.6f} - Diferença: {diferenca:.1f}x")
        