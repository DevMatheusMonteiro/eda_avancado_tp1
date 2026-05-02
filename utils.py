class BinaryHeap:
    def __init__(self, dados: list = None):
        self.__dados = list(dados) if dados else []

    def __pai(self, i: int) -> int:
        return (i - 1) // 2

    def __filho_esq(self, i: int) -> int:
        return 2 * i + 1

    def __filho_dir(self, i: int) -> int:
        return 2 * i + 2

    def insert(self, valor) -> list:
        self.__dados.append(valor)
        i = len(self.__dados) - 1
        trocas = []
        while i > 0 and self.__dados[i] > self.__dados[self.__pai(i)]:
            pai = self.__pai(i)
            trocas.append((i, pai))
            self.__dados[i], self.__dados[pai] = self.__dados[pai], self.__dados[i]
            i = pai
        return trocas

    def extract_max(self) -> tuple:
        if not self.__dados:
            return None, []
        if len(self.__dados) == 1:
            return self.__dados.pop(), []
        maximo = self.__dados[0]
        self.__dados[0] = self.__dados.pop()
        i = 0
        trocas = []
        while True:
            esq = self.__filho_esq(i)
            dir = self.__filho_dir(i)
            maior = i
            if esq < len(self.__dados) and self.__dados[esq] > self.__dados[maior]:
                maior = esq
            if dir < len(self.__dados) and self.__dados[dir] > self.__dados[maior]:
                maior = dir
            if maior == i:
                break
            trocas.append((i, maior))
            self.__dados[i], self.__dados[maior] = self.__dados[maior], self.__dados[i]
            i = maior
        return maximo, trocas

    def contains(self, valor) -> tuple:
        visitados = []
        for i, v in enumerate(self.__dados):
            visitados.append(i)
            if v == valor:
                return True, visitados
        return False, visitados

    def delete(self, valor) -> tuple:
        indice = -1
        for i, v in enumerate(self.__dados):
            if v == valor:
                indice = i
                break
        if indice == -1:
            return False, []
        if indice == len(self.__dados) - 1:
            self.__dados.pop()
            return True, []
        valor_antigo = self.__dados[indice]
        self.__dados[indice] = self.__dados.pop()
        novo_valor = self.__dados[indice]
        trocas = []
        i = indice
        if novo_valor > valor_antigo:
            while i > 0 and self.__dados[i] > self.__dados[self.__pai(i)]:
                pai = self.__pai(i)
                trocas.append((i, pai))
                self.__dados[i], self.__dados[pai] = self.__dados[pai], self.__dados[i]
                i = pai
        else:
            while True:
                esq = self.__filho_esq(i)
                dir = self.__filho_dir(i)
                maior = i
                if esq < len(self.__dados) and self.__dados[esq] > self.__dados[maior]:
                    maior = esq
                if dir < len(self.__dados) and self.__dados[dir] > self.__dados[maior]:
                    maior = dir
                if maior == i:
                    break
                trocas.append((i, maior))
                self.__dados[i], self.__dados[maior] = self.__dados[maior], self.__dados[i]
                i = maior
        return True, trocas

    @classmethod
    def build_heap(cls, array: list) -> tuple:
        heap = cls(array)
        n = len(heap.__dados)
        log = []
        for i in range((n - 2) // 2, -1, -1):
            trocas = []
            j = i
            while True:
                esq = 2 * j + 1
                dir = 2 * j + 2
                maior = j
                if esq < n and heap.__dados[esq] > heap.__dados[maior]:
                    maior = esq
                if dir < n and heap.__dados[dir] > heap.__dados[maior]:
                    maior = dir
                if maior == j:
                    break
                trocas.append((j, maior))
                heap.__dados[j], heap.__dados[maior] = heap.__dados[maior], heap.__dados[j]
                j = maior
            log.append((i, trocas, list(heap.__dados)))
        return heap, log

    @property
    def dados(self) -> list:
        return self.__dados.copy()

    def snapshot(self) -> list:
        return self.__dados.copy()

def is_valid_heap(array: list) -> tuple:
    n = len(array)
    for i in range(n):
        esq = 2 * i + 1
        dir = 2 * i + 2
        if esq < n and array[esq] > array[i]:
            return False, (i, esq)
        if dir < n and array[dir] > array[i]:
            return False, (i, dir)
    return True, None
