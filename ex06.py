from utils import BinaryHeap

def montar_heap(valores: list) -> BinaryHeap:
    heap = BinaryHeap()
    for v in valores:
        heap.insert(v)
    return heap

def deletar_heap(heap: BinaryHeap, valor: int) -> None:
    print(f"delete({valor})")
    print(f"antes: {heap.snapshot()}")
    encontrado, trocas = heap.delete(valor)
    if not encontrado:
        print(f"valor {valor} não encontrado na heap")
        return
    print(f"trocas: {trocas}")
    print(f"depois: {heap.snapshot()}")

# Complexidade de delete(valor): O(n)
# O custo dominante é a busca linear pelo valor (O(n)), pois a propriedade
# de heap não impõe ordem entre irmãos e não permite descartar subárvores.
# Após encontrar o elemento, a reorganização (sift-up ou sift-down) custa
# O(log n). O total é O(n) + O(log n) = O(n).
# Impacto no desempenho global:
# delete() torna a heap ineficiente para remoções arbitrárias frequentes.
# Se buscas e deleções por valor forem comuns, a estrutura correta é uma
# BST balanceada (O(log n) para busca e remoção) ou heap + tabela hash
# de posições para O(log n) por deleção sem a busca linear.

# Caso 1: valor existente
h1 = montar_heap([100, 80, 90, 60, 70, 85, 88])
print("Caso 1 - valor existente:")
deletar_heap(h1, 70)

# Caso 2: valor inexistente
h4 = montar_heap([100, 80, 90, 60, 70, 85, 88])
print("\nCaso 2 - valor inexistente:")
deletar_heap(h4, 999)
