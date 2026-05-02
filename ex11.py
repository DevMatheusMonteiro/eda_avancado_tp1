import math
from tabulate import tabulate
from utils import BinaryHeap

# Métrica: passos = comparações entre elementos + trocas.
# Pior caso: array em ordem crescente.
# insert n vezes: cada elemento sobe até a raiz -> O(n log n)
# build_heap: sift-down de baixo para cima -> O(n)
# extract_max n vezes: cada extração faz sift-down completo -> O(n log n)
# contains: varredura linear, elemento ausente -> O(n)
# delete: busca linear + reorganização -> O(n)

def medir_insert(array: list) -> int:
    heap = BinaryHeap()
    for v in array:
        heap.insert(v)
    return heap.passos

def medir_build(array: list) -> tuple:
    heap, _ = BinaryHeap.build_heap(array)
    return heap, heap.passos

def medir_extract_max(heap: BinaryHeap) -> int:
    heap.reset_passos()
    n = len(heap.dados)
    for _ in range(n):
        heap.extract_max()
    return heap.passos

def medir_contains(array: list) -> int:
    heap = BinaryHeap()
    for v in array:
        heap.insert(v)
    heap.reset_passos()
    # pior caso: buscar elemento ausente (percorre tudo)
    heap.contains(-1)
    return heap.passos

def medir_delete(array: list) -> int:
    heap = BinaryHeap()
    for v in array:
        heap.insert(v)
    heap.reset_passos()
    # pior caso: deletar elemento que esta no final do array interno
    heap.delete(array[0])
    return heap.passos

tamanhos = [100, 500, 1000, 5000, 10000]
linhas = []

for n in tamanhos:
    array = list(range(1, n + 1))

    p_insert = medir_insert(array)
    heap_built, p_build = medir_build(array)
    p_extract = medir_extract_max(heap_built)
    p_contains = medir_contains(array)
    p_delete = medir_delete(array)

    linhas.append({
        "n": n,
        "insert": p_insert,
        "ref n*log2n (insert)": int(n * math.log2(n)),
        "build_heap": p_build,
        "ref n (build_heap)": n,
        "extract_max": p_extract,
        "ref n*log2n (extract_max)": int(n * math.log2(n)),
        "contains": p_contains,
        "ref n (contains)": n,
        "delete": p_delete,
        "ref n (delete)": n
    })

print(tabulate(linhas, headers="keys"))
