class BinaryHeap:
    def __init__(self):
        self.__dados = []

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
