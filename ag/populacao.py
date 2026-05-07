from ag.individuo import gerar_cromossomo


def inicializar_populacao(tamanho_populacao):
    """
    Cria uma lista de indivíduos (cromossomos) aleatórios.

    Args:
        tamanho_populacao (int): O número de indivíduos a serem gerados.

    Returns:
        list: Uma lista de strings binárias.
    """
    return [gerar_cromossomo() for _ in range(tamanho_populacao)]
