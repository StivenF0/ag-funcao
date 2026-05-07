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
        # math.exp pode lançar OverflowError para valores muito grandes de -x (x muito negativo)
        # O intervalo é [-10, 10], então e^10 é ~22026, o que é seguro.
        valor = math.fabs(math.exp(-x) - (y**2) + 1) + 1e-4
    except OverflowError:
        # Fallback para valores extremos, embora não deva ocorrer no intervalo [-10, 10]
        valor = float("inf")

    return valor
