from typing import Any, Dict, List

from ag.crossover import crossover_ponto_unico
from ag.fitness import calcular_fitness
from ag.individuo import decodificar_individuo
from ag.mutacao import mutacao_bit_a_bit
from ag.populacao import inicializar_populacao
from ag.selecao import selecao_torneio


def executar_ag(
    tamanho_populacao: int = 100,
    geracoes: int = 500,
    taxa_crossover: float = 0.8,
    taxa_mutacao: float = 0.01,
    k_torneio: int = 3,
) -> Dict[str, Any]:
    """
    Executa o laço principal do Algoritmo Genético.
    Implementa elitismo (preservação do melhor indivíduo).
    """
    # 1. Inicialização
    populacao = inicializar_populacao(tamanho_populacao)
    historico_melhor_fitness: List[float] = []

    melhor_global = None
    melhor_fitness_global = float("-inf")

    for _ in range(geracoes):
        # 2. Avaliação de Aptidão
        fitness_scores = [calcular_fitness(ind) for ind in populacao]

        # Encontrar o melhor da geração atual para elitismo
        melhor_geracao_idx = fitness_scores.index(max(fitness_scores))
        melhor_geracao = populacao[melhor_geracao_idx]
        melhor_fitness_geracao = fitness_scores[melhor_geracao_idx]

        # Atualizar o melhor global
        if melhor_fitness_geracao > melhor_fitness_global:
            melhor_fitness_global = melhor_fitness_geracao
            melhor_global = melhor_geracao

        historico_melhor_fitness.append(melhor_fitness_global)

        # 3. Criação da Nova Geração
        nova_populacao = []

        # Aplicar Elitismo: o melhor da geração anterior entra direto na nova
        nova_populacao.append(melhor_geracao)

        # Preencher o resto da população
        while len(nova_populacao) < tamanho_populacao:
            # Seleção
            pai1 = selecao_torneio(populacao, fitness_scores, k=k_torneio)
            pai2 = selecao_torneio(populacao, fitness_scores, k=k_torneio)

            # Crossover
            filho1, filho2 = crossover_ponto_unico(pai1, pai2, taxa_crossover)

            # Mutação
            filho1 = mutacao_bit_a_bit(filho1, taxa_mutacao)
            filho2 = mutacao_bit_a_bit(filho2, taxa_mutacao)

            # Adicionar à nova população (respeitando o limite de tamanho)
            nova_populacao.append(filho1)
            if len(nova_populacao) < tamanho_populacao:
                nova_populacao.append(filho2)

        populacao = nova_populacao

    # Resultados Finais
    x_final, y_final = decodificar_individuo(melhor_global)

    return {
        "melhor_x": x_final,
        "melhor_y": y_final,
        "fitness": melhor_fitness_global,
        "historico": historico_melhor_fitness,
        "cromossomo": melhor_global,
    }
