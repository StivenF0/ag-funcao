import random


def crossover_ponto_unico(pai1, pai2, taxa_crossover=1):
    if random.random() < taxa_crossover:
        ponto = random.randint(1, len(pai1) - 1)

        filho1 = pai1[:ponto] + pai2[ponto:]
        filho2 = pai2[:ponto] + pai1[ponto:]

        return filho1, filho2

    return pai1, pai2
