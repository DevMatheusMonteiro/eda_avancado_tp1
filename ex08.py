from utils import BinaryHeap, is_valid_heap

# Algoritmo: percorre os nós internos de baixo para cima
# (do índice (n-2)//2 ate 0) aplicando sift-down em cada um. Folhas são
# ignoradas, pois já satisfazem a propriedade trivialmente.
# Por que é O(n) e nao O(n log n):
# A maioria dos nós fica nos níveis inferiores da árvore e percorre poucos
# níveis no sift-down. A soma das alturas de todos os nós de uma árvore
# completa com n elementos converge para O(n). Inserir um a um custaria
# O(n log n) porque cada inserção pode subir até a raiz.

def demo(descricao: str, array: list) -> None:
    print(f"{descricao}")
    print(f"inicial: {array}")
    heap, log = BinaryHeap.build_heap(array)
    for i, trocas, estado in log:
        print(f"sift-down i={i}: trocas={trocas} -> {estado}")
    if not log:
        print("nenhum sift-down necessário (array já é heap válida)")
    valido, _ = is_valid_heap(heap.snapshot())
    print(f"final: {heap.snapshot()} válida={valido}")
    print()

demo("1 elemento", [42])
demo("2 elementos", [1, 5])
demo("Array arbitrário (7)", [5, 3, 8, 1, 7, 2, 9])
demo("Ordem crescente (7)", [1, 2, 3, 4, 5, 6, 7])
demo("Ordem decrescente (7)", [7, 6, 5, 4, 3, 2, 1])
demo("Array arbitrário (10)", [4, 10, 3, 5, 1, 8, 9, 2, 7, 6])
demo("Ordem crescente (15)", list(range(1, 16)))
