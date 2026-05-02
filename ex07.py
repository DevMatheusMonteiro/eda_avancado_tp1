from utils import BinaryHeap, is_valid_heap

# Algoritmo: percorre todos os índices do array verificando, para cada nó i,
# se o filho esquerdo (2i+1) e o filho direito (2i+2) - quando existem -
# são menores ou iguais ao pai. A primeira violação encontrada encerra a
# verificação imediatamente e retorna False.
# Justificativa: como a heap é representada nível a nível no array, iterar
# linearmente cobre todas as relações pai-filho exatamente uma vez. Não é
# necessário percorrer subárvores recursivamente, os índices já fazem isso.
# Complexidade: O(n) no pior caso (array válido, todas as relações verificadas).
# Melhor caso O(1): violação na primeira relação verificada (índices 0 e 1).

def checar(descricao: str, array: list) -> None:
    valido, violacao = is_valid_heap(array)
    status = "válida" if valido else "inválida"
    print(f"{descricao}")
    print(f"array: {array}")
    if violacao:
        pai, filho = violacao
        print(f"resultado: {status} -> array[{filho}]={array[filho]} > array[{pai}]={array[pai]}")
    else:
        print(f"resultado: {status}")
    print()

heap = BinaryHeap()
for v in [50, 30, 40, 10, 20, 35, 25]:
    heap.insert(v)

# Arrays válidos
checar("Heap válida - construída pela classe", heap.snapshot())
checar("Heap válida - um elemento", [42])
checar("Heap válida - array vazio", [])

# Arrays inválidos
checar("Inválida - violação na raiz", [40, 50, 30])
checar("Inválida - violação em nível interno", [50, 30, 40, 10, 45, 35, 25])
checar("Inválida - violação em nível interno", [50, 30, 20, 10, 25, 15, 30])
