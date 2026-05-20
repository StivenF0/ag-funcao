from ag.individuo import gerar_cromossomo


def inicializar_populacao(tamanho_populacao):
    return [gerar_cromossomo() for _ in range(tamanho_populacao)]
