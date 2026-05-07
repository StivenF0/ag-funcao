import random


def mutacao_bit_a_bit(cromossomo, taxa_mutacao=0.01):
    """
    Realiza a mutação bit a bit em um cromossomo.
    Para cada bit, há uma probabilidade 'taxa_mutacao' de ele ser invertido.

    Args:
        cromossomo (str): String binária representando o indivíduo.
        taxa_mutacao (float): Probabilidade de mutação para cada bit (ex: 0.01 = 1%).

    Returns:
        str: O cromossomo resultante após o processo de mutação.
    """
    bits = list(cromossomo)
    for i in range(len(bits)):
        if random.random() < taxa_mutacao:
            # Inverte o bit: '0' vira '1' e '1' vira '0'
            bits[i] = "1" if bits[i] == "0" else "0"

    return "".join(bits)
