import math

from ag.individuo import decodificar_individuo


def calcular_fitness(cromossomo):
    """
    Calcula o valor da função f(x, y) = |e^(-x) - y^2 + 1| + 10^(-4).
    Como o objetivo é encontrar o máximo global, o valor da função
    é usado diretamente como a aptidão (fitness) do indivíduo.
    """
    x, y = decodificar_individuo(cromossomo)

    # f(x, y) = |e^(-x) - y^2 + 1| + 10^-4
    try:
        # math.exp pode lançar OverflowError para valores muito grandes
        valor = math.fabs(math.exp(-x) - (y**2) + 1) + 1e-4
    except OverflowError:
        # Fallback para valores extremos
        valor = float("inf")

    return valor
