import random


def crossover_ponto_unico(pai1, pai2, taxa_crossover=0.8):
    """
    Realiza o cruzamento de ponto único entre dois pais para gerar dois filhos.

    Args:
        pai1 (str): Cromossomo do primeiro pai.
        pai2 (str): Cromossomo do segundo pai.
        taxa_crossover (float): Probabilidade de ocorrer o cruzamento.

    Returns:
        tuple: (filho1, filho2) que podem ser novos indivíduos ou cópias dos pais.
    """
    if random.random() < taxa_crossover:
        # Escolhe um ponto de corte (entre o índice 1 e o penúltimo bit)
        # para garantir que haja troca real de material genético.
        ponto = random.randint(1, len(pai1) - 1)

        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]

        return filho1, filho2

    # Se não houver crossover, os filhos são cópias exatas dos pais
    return pai1, pai2
