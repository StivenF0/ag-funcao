# Algoritmo Genético - Maximização de Função

Este projeto implementa um **Algoritmo Genético (AG)** binário para encontrar o máximo global de uma função real específica, conforme solicitado no trabalho da disciplina de Inteligência Artificial da UFERSA.

## Problema

Encontrar o máximo global da função:
$$f(x,y) = |e^{-x} - y^2 + 1| + 10^{-4}$$

No intervalo:
$$x, y \in [-10, 10]$$

Com precisão de pelo menos **0.005**.

## Especificações Técnicas

- **Codificação:** Binária (12 bits por variável, totalizando 24 bits por indivíduo).
  - Com 12 bits, temos $2^{12} = 4096$ divisões.
  - Precisão alcançada: $\frac{10 - (-10)}{4096 - 1} \approx 0.00488$ (satisfaz o requisito de 0.005).
- **População:** 100 indivíduos.
- **Seleção:** Torneio (k=3).
- **Cruzamento (Crossover):** Ponto único com taxa de 80%.
- **Mutação:** Bit-a-bit com taxa de 1%.
- **Elitismo:** Preservação do melhor indivíduo de cada geração.
- **Critério de Parada:** 500 gerações.

## Requisitos

- [Python 3.13+](https://www.python.org/)
- [uv](https://github.com/astral-sh/uv) (Gerenciador de pacotes e ambientes)

## Como Executar

1. **Instalar dependências:**
   O projeto utiliza o `uv` para gerenciar dependências de forma rápida.
   ```bash
   uv sync
   ```

2. **Rodar o algoritmo:**
   ```bash
   uv run main.py
   ```

Ao final da execução, o terminal exibirá as coordenadas `(x, y)` que maximizam a função, o valor de fitness alcançado e gerará um arquivo `convergencia_ag.png` com o gráfico de evolução da população.

## Estrutura do Projeto

- `ag/individuo.py`: Lógica de codificação/decodificação binária.
- `ag/fitness.py`: Implementação da função alvo.
- `ag/populacao.py`: Inicialização da população.
- `ag/selecao.py`: Operador de seleção por torneio.
- `ag/crossover.py`: Operador de cruzamento de ponto único.
- `ag/mutacao.py`: Operador de mutação bit-a-bit.
- `ag/algoritmo.py`: Orquestração do laço principal do AG.
- `main.py`: Ponto de entrada e visualização de resultados.

---
**Curso:** Ciência da Computação - UFERSA  
**Disciplina:** Inteligência Artificial  
**Professor:** Danniel Cavalcante Lopes