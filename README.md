# ex12 - Documentação Arquitetural da Implementação de Heap

## Visão Geral da Arquitetura

O projeto implementa uma **heap binária de máximo** encapsulada na classe `BinaryHeap` (arquivo `utils.py`). A classe é complementada pela função autônoma `is_valid_heap`, e cada exercício (`ex03` a `ex11`) isola e demonstra empiricamente uma operação ou propriedade específica.

### Estrutura de arquivos

```
utils.py - classe BinaryHeap + função is_valid_heap
ex01.md - fundamentação conceitual: problema do helpdesk
ex02.md - definição formal da invariante da heap
ex03.py - insert
ex04.py - extract_max
ex05.py - contains
ex06.py - delete
ex07.py - is_valid_heap
ex08.py - build_heap
ex09.py - k maiores elementos
ex10.py - comparação insert incremental vs build_heap
ex11.py - medição empírica de complexidade
```

---

## Representação Interna: Array de Nível

### Decisão

A heap é armazenada em uma lista Python (`__dados`) usando mapeamento de índices para simular a árvore binária completa:

- Pai de `i`: `(i - 1) // 2`
- Filho esquerdo de `i`: `2 * i + 1`
- Filho direito de `i`: `2 * i + 2`

### Justificativa

Uma árvore binária completa tem a propriedade de que, quando seus nós são numerados em ordem de nível, os índices dos filhos de qualquer nó `i` são exatamente `2i+1` e `2i+2`. Isso elimina completamente a necessidade de ponteiros explícitos.

Consequências:

- A completude da árvore é mantida automaticamente: `append` ao final do array equivale a inserir a próxima folha da esquerda no nível mais baixo incompleto.
- Acesso a pai e filhos é O(1).
- Localidade de cache: elementos adjacentes na árvore ficam próximos na memória.

### Propriedade formal preservada

Heap de máximo: para todo nó interno `i`, `dados[i] >= dados[2i+1]` e `dados[i] >= dados[2i+2]` (quando os filhos existem).

Essa invariante é a única restrição estrutural. Não há relação de ordem entre elementos de subárvores diferentes, o que distingue a heap de uma BST.

---

## Instrumentação de Passos

### Decisão

O atributo privado `__passos` acumula o número de comparações entre elementos mais o número de trocas realizadas. Ele é exposto via propriedade `passos` e pode ser zerado com `reset_passos()`.

### Justificativa

Toda a análise de complexidade do projeto é empírica, não apenas assintótica. O contador permite verificar numericamente que as operações se comportam como O(log n), O(n) ou O(n log n) ao comparar `passos` com as referencias `n` e `n * log2(n)` (`ex11.py`).

---

## Operações e Decisões Algorítmicas

### `insert(valor)` - O(log n)

Algoritmo:

1. Acrescentar valor ao final do array (nova folha).
2. Comparar com o pai, se maior, trocar e subir.
3. Repetir ate chegar à raiz ou o pai ser maior.

### `extract_max()` - O(log n)

Algoritmo:

1. Salvar raiz.
2. Mover última folha para a raiz.
3. Comparar com o maior filho, se menor, trocar e descer.
4. Repetir até nenhum filho ser maior.

### `contains(valor)` - O(n)

Algoritmo: percorrer todos os elementos do array, registrando índices visitados.

### `delete(valor)` - O(n)

Algoritmo:

1. Busca linear pelo valor (O(n)).
2. Substituir o elemento encontrado pela última folha.
3. Comparar o valor substituto com o valor removido:
   - Se substituto maior que removido: sift-up (o novo valor viola a invariante com o pai).
   - Se substituto menor que removido: sift-down (o novo valor viola a invariante com os filhos).
   - Se igual: nenhuma reorganização necessária.

### `build_heap(array)` - O(n)

Algoritmo:

1. Copiar o array bruto para o heap.
2. Para cada nó interno, de baixo para cima (índice `(n-2)//2` até 0), aplicar sift-down nesse nó.
3. Folhas (índices maiores que `(n-2)//2`) são ignoradas: já satisfazem a invariante.

### `is_valid_heap(array)` - O(n)

Algoritmo: para cada nó `i`, verificar se `filho_esq <= array[i]` e `filho_dir <= array[i]`. Retornar imediatamente ao encontrar a primeira violação.

---

## Relação das Decisões com as Propriedades Formais da Heap

- **Completude da árvore**: `append` ao final garante a próxima folha na ordem BFS, `pop()` remove sempre a última folha. Nenhuma operação quebra essa estrutura.

- **Invariante de máximo** (pai >= filhos): toda operação que move elementos termina com sift-up ou sift-down para restaurar a relação pai-filho em toda a cadeia afetada.

- **Raiz e o máximo global**: se cada pai é maior ou igual a seus filhos, o maior elemento nao pode estar em nenhum filho, está na raiz.

- **Altura O(log n)**: a completude garante que uma árvore com `n` nós tem altura `floor(log2(n))`, o que limita superiormente o custo de sift-up e sift-down.

- **Ausência de ordem total entre irmãos**: nenhuma operação força relação entre subárvores irmãs. Isso é intencional e é exatamente o que torna `contains` e `delete` O(n).

---
