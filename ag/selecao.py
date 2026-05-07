import random


def selecao_torneio(populacao, fitness_scores, k=3):
    """
    Realiza a seleção por torneio.

    Args:
        populacao (list): Lista de cromossomos da população atual.
        fitness_scores (list): Lista com os valores de fitness correspondentes a cada indivíduo.
        k (int): Número de indivíduos que participam de cada torneio.

    Returns:
        str: O cromossomo do vencedor do torneio (indivíduo com maior fitness).
    """
    # Seleciona k índices aleatórios da população
    selecionados_indices = random.sample(range(len(populacao)), k)

    vencedor_indice = selecionados_indices[0]
    maior_fitness = fitness_scores[vencedor_indice]

    # Compara o fitness entre os k selecionados
    for i in selecionados_indices[1:]:
        if fitness_scores[i] > maior_fitness:
            maior_fitness = fitness_scores[i]
            vencedor_indice = i

    return populacao[vencedor_indice]
