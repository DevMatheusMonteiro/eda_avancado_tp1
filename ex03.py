from utils import BinaryHeap

def testar_sequencia(nome: str, valores: list) -> None:
    heap = BinaryHeap()
    total = 0
    print(f"\n{nome}: {valores}")
    for valor in valores:
        trocas = heap.insert(valor)
        total += len(trocas)
        print(f"insert({valor:2d}) -> trocas: {trocas}")
    print(f"total de trocas: {total}")


# Pior caso: sequência crescente força sift-up máximo em cada inserção.
# O novo elemento é sempre o maior, sobe até a raiz percorrendo todos os
# níveis. Para n elementos, cada inserção custa O(log n), totalizando
# O(n log n) trocas na sequência inteira.
# Melhor caso: sequência decrescente nenhum elemento precisa subir,
# custo O(1) por inserção, O(n) no total.
testar_sequencia("Crescente", [10, 20, 30, 40, 50])
testar_sequencia("Decrescente", [50, 40, 30, 20, 10])
testar_sequencia("Aleatória", [30, 10, 50, 20, 40])
