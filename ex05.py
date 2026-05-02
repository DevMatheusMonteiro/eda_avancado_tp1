from utils import BinaryHeap

def buscar_heap(valores):
    heap = BinaryHeap()
    for v in valores:
        heap.insert(v)
    print(f"Array: {heap.snapshot()}")
    for alvo in [35, 20, 99]:
        encontrado, visitados = heap.contains(alvo)
        status = "encontrado" if encontrado else "não encontrado"
        print(f"\ncontains({alvo}): {status}")
        print(f"índices visitados: {visitados}")
        print(f"comparações: {len(visitados)}/{len(heap.snapshot())}")

# Algoritmo: varredura linear do array interno.
# A propriedade de heap (pai >= filhos) não impõe ordem entre elementos
# de subárvores diferentes nem entre irmãos, portanto não há como descartar
# regiões do array sem verificá-las. A busca precisa percorrer todos os
# elementos no pior caso.
# Complexidade: O(n)
# - Melhor caso O(1): valor encontrado na raiz (índice 0).
# - Pior caso O(n): valor está na última posição ou não existe na heap.
# Por que heap não é adequada para buscas frequentes:
# Uma BST balanceada garante busca em O(log n) explorando
# a ordenação total entre nós. A heap mantém apenas a relação pai >= filho,
# sem ordenação entre irmãos, não há como decidir em qual subárvore buscar.
# Aplicações que misturam extração de máximo com buscas frequentes devem
# combinar heap com uma tabela hash (O(1) por busca) ou trocar para outra
# estrutura.
buscar_heap([50, 30, 40, 10, 20, 35, 25])
