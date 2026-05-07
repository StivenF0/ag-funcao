import matplotlib.pyplot as plt

from ag.algoritmo import executar_ag


def main():
    print("=" * 50)
    print("Algoritmo Genético - Maximização de f(x, y)")
    print("f(x, y) = |e^(-x) - y^2 + 1| + 10^-4")
    print("=" * 50)

    # Parâmetros do Algoritmo Genético
    tamanho_populacao = 100
    geracoes = 500
    taxa_crossover = 0.8
    taxa_mutacao = 0.01
    k_torneio = 3

    print("\nExecutando AG com os parâmetros:")
    print(f" - tamanho_populacao: {tamanho_populacao}")
    print(f" - geracoes: {geracoes}")
    print(f" - taxa_crossover: {taxa_crossover}")
    print(f" - taxa_mutacao: {taxa_mutacao}")
    print(f" - k_torneio: {k_torneio}")

    # Execução do algoritmo
    resultado = executar_ag(
        tamanho_populacao=tamanho_populacao,
        geracoes=geracoes,
        taxa_crossover=taxa_crossover,
        taxa_mutacao=taxa_mutacao,
        k_torneio=k_torneio,
    )

    print("\n" + "=" * 50)
    print("RESULTADO FINAL")
    print("=" * 50)
    print(f"Melhor x: {resultado['melhor_x']:.6f}")
    print(f"Melhor y: {resultado['melhor_y']:.6f}")
    print(f"Valor máximo f(x, y): {resultado['fitness']:.6f}")
    print(f"Cromossomo (binário): {resultado['cromossomo']}")
    print("=" * 50)

    # Plotagem do gráfico de convergência
    plt.figure(figsize=(10, 6))
    plt.plot(resultado["historico"], label="Melhor Fitness (Global)")
    plt.title("Convergência do Algoritmo Genético")
    plt.xlabel("Geração")
    plt.ylabel("Aptidão (Fitness)")
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.legend()

    # Se houver interface gráfica disponível, exibe o plot
    try:
        plt.show()
    except Exception:
        print(
            "Ambiente sem interface gráfica detectado. Use o arquivo PNG para visualizar os resultados."
        )


if __name__ == "__main__":
    main()
