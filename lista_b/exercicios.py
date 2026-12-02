"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    """Uma unica passagem completa da esquerda para a direita, trocando
    vizinhos fora de ordem. Devolve uma copia; nao altera a entrada."""
    def passagem_bubble(lista):
    resultado = lista.copy()

    for i in range(len(resultado) - 1):
        if resultado[i] > resultado[i + 1]:
            resultado[i], resultado[i + 1] = resultado[i + 1], resultado[i]

    return resultado


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
    def bubble_sort(lista):
    resultado = lista.copy()
    comparacoes = 0
    trocas = 0

    for fim in range(len(resultado) - 1, 0, -1):
        houve_troca = False

        for i in range(fim):
            comparacoes += 1

            if resultado[i] > resultado[i + 1]:
                resultado[i], resultado[i + 1] = resultado[i + 1], resultado[i]
                trocas += 1
                houve_troca = True

        if not houve_troca:
            break

    return resultado, comparacoes, trocas


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
    def selection_sort(lista):
    resultado = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(resultado) - 1):
        menor = i

        for j in range(i + 1, len(resultado)):
            comparacoes += 1

            if resultado[j] < resultado[menor]:
                menor = j

        if menor != i:
            resultado[i], resultado[menor] = resultado[menor], resultado[i]
            trocas += 1

    return resultado, comparacoes, trocas


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    def insertion_sort(lista):
    resultado = lista.copy()

    for i in range(1, len(resultado)):
        valor = resultado[i]
        j = i - 1

        while j >= 0 and resultado[j] > valor:
            resultado[j + 1] = resultado[j]
            j -= 1

        resultado[j + 1] = valor

    return resultado


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    def soma_maxima_janela(lista, k):
    soma = sum(lista[:k])
    maior_soma = soma

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]

        if soma > maior_soma:
            maior_soma = soma

    return maior_soma


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    """True se a sequencia for igual de tras para frente. Maiusculas e
    espacos contam."""
    def conta_janelas_acima(lista, k, limite):
    soma = sum(lista[:k])
    quantidade = 0

    if soma > limite:
        quantidade += 1

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]

        if soma > limite:
            quantidade += 1

    return quantidade


def par_que_soma(lista, alvo):
    """Lista JA ORDENADA. Dois indices distintos cuja soma e alvo, ou
    (-1, -1). Use dois indices, sem laco dentro de laco."""
    def conta_frequencias(lista):
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    return frequencias


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    def mais_frequente(lista):
    frequencias = conta_frequencias(lista)
    maior = max(frequencias.values())

    for valor in lista:
        if frequencias[valor] == maior:
            return valor


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    def soma_maxima_janela(lista, k):
    soma = sum(lista[:k])
    maior_soma = soma

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]
        maior_soma = max(maior_soma, soma)

    return maior_soma


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    def conta_janelas_acima(lista, k, limite):
    soma = sum(lista[:k])
    quantidade = 0

    if soma > limite:
        quantidade += 1

    for i in range(k, len(lista)):
        soma += lista[i] - lista[i - k]

        if soma > limite:
            quantidade += 1

    return quantidade


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    def conta_frequencias(lista):
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    return frequencias


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    def mais_frequente(lista):
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    maior = max(frequencias.values())

    for valor in lista:
        if frequencias[valor] == maior:
            return valor


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    def primeiro_unico(lista):
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1

    for valor in lista:
        if frequencias[valor] == 1:
            return valor

    return None
