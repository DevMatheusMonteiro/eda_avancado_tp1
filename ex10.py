from utils import BinaryHeap

# Algoritmo: build_heap O(n) + k extrações O(k log n) = O(n + k log n).
# Vantagem sobre ordenação completa O(n log n): quando k < n, evita ordenar
# elementos que nunca serão usados.
def k_maiores(array: list, k: int) -> list:
    heap, _ = BinaryHeap.build_heap(array)
    resultado = []
    for _ in range(k):
        maximo, _ = heap.extract_max()
        resultado.append(maximo)
    return resultado

def demo(array: list, k: int) -> None:
    resultado = k_maiores(array, k)
    print(f"array (n={len(array)}): {array}")
    print(f"k={k} maiores: {resultado}\n")

array_pequeno  = [5, 3, 8, 1, 7, 2, 9, 4, 6]
array_grande   = list(range(1, 21))

demo(array_pequeno, 1)
demo(array_pequeno, 3)
demo(array_pequeno, 5)
demo(array_pequeno, len(array_pequeno))
demo(array_grande,  5)
demo(array_grande,  10)
