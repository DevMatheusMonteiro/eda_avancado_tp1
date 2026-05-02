from utils import BinaryHeap

# Inserção incremental: O(n log n)
# Cada insert() faz sift-up, que no pior caso percorre log n níveis.
# Para n elementos: n × O(log n) = O(n log n).
# Os primeiros elementos inseridos ocupam posições próximas à raiz e
# podem ter que subir muitos níveis conforme a heap cresce.
# build_heap: O(n)
# Aplica sift-down nos nós internos de baixo para cima.
# A maioria dos nós fica nos níveis inferiores e faz poucas trocas.
# A soma das alturas de todos os nós converge para O(n).

def comparar(array: list) -> None:
    print(f"array: {array} (n={len(array)})")

    trocas_insert = 0
    heap_inc = BinaryHeap()
    for v in array:
        trocas = heap_inc.insert(v)
        trocas_insert += len(trocas)
    _, log = BinaryHeap.build_heap(array)
    trocas_build = sum(len(trocas) for _, trocas, _ in log)
    print(f"inserção incremental: {trocas_insert} trocas")
    print(f"build_heap: {trocas_build} trocas")
    print(f"redução: {trocas_insert - trocas_build} trocas a menos com build_heap\n")

comparar([5, 3, 8, 1, 7, 2, 9])
comparar([1, 2, 3, 4, 5, 6, 7])
comparar(list(range(1, 16)))
comparar(list(range(1, 32)))
