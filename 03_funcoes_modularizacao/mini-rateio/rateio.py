"""Funções para dividir uma despesa sem arredondar valores em reais."""


def ler_centavos(texto):
    """Transforma '10,50' ou '10.50' em 1050; não aceita separador de milhar."""
    partes = texto.strip().replace(",", ".").split(".")
    if (
        len(partes) > 2
        or not partes[0].isascii()
        or not partes[0].isdecimal()
    ):
        raise ValueError("Informe um valor como 10,50, sem R$ ou separador de milhar.")

    fracao = partes[1] if len(partes) == 2 else "00"
    if not fracao.isascii() or not fracao.isdecimal() or len(fracao) > 2:
        raise ValueError("Use uma ou duas casas decimais após a vírgula ou o ponto.")

    centavos = int(partes[0]) * 100 + int(fracao.ljust(2, "0"))
    if centavos == 0:
        raise ValueError("O total deve ser maior que zero.")
    return centavos


def dividir_conta(total_centavos, pessoas):
    """Distribui o resto de um em um, começando pela primeira pessoa."""
    if total_centavos <= 0 or pessoas <= 0:
        raise ValueError("O total e a quantidade de pessoas devem ser positivos.")

    cota_base, resto = divmod(total_centavos, pessoas)
    cotas = []
    for indice in range(pessoas):
        cota = cota_base
        if indice < resto:
            cota += 1
        cotas.append(cota)
    return cotas


def formatar_reais(centavos):
    reais, resto = divmod(centavos, 100)
    return f"R$ {reais},{resto:02d}"
