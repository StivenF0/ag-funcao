import random

# Parâmetros globais para a codificação
BITS_POR_VARIAVEL = 12
INTERVALO_MIN = -10
INTERVALO_MAX = 10


def gerar_cromossomo():
    """
    Gera um cromossomo aleatório de 24 bits (12 para x, 12 para y).
    Retorna uma string de '0's e '1's.
    """
    return "".join(random.choice("01") for _ in range(2 * BITS_POR_VARIAVEL))


def bin_para_decimal(bin_str):
    """Converte uma string binária em um inteiro."""
    return int(bin_str, 2)


def decodificar_valor(bin_segmento):
    """
    Mapeia um segmento binário de BITS_POR_VARIAVEL para o intervalo [INTERVALO_MIN, INTERVALO_MAX].
    Fórmula: valor = min + inteiro_binario * (max - min) / (2^n - 1)
    """
    inteiro = bin_para_decimal(bin_segmento)
    max_bin = (2**BITS_POR_VARIAVEL) - 1

    valor_mapeado = INTERVALO_MIN + (
        inteiro * (INTERVALO_MAX - INTERVALO_MIN) / max_bin
    )
    return valor_mapeado


def decodificar_individuo(cromossomo):
    """
    Decodifica o cromossomo de 24 bits em um par (x, y).
    """
    segmento_x = cromossomo[:BITS_POR_VARIAVEL]
    segmento_y = cromossomo[BITS_POR_VARIAVEL:]

    x = decodificar_valor(segmento_x)
    y = decodificar_valor(segmento_y)

    return x, y
