"""Interface de terminal para o rateio de uma despesa."""

import argparse

from rateio import dividir_conta, formatar_reais, ler_centavos


def main():
    parser = argparse.ArgumentParser(description="Divida uma despesa em centavos.")
    parser.add_argument("total", help="Total em reais, sem separador de milhar (ex.: 10,00)")
    parser.add_argument("pessoas", type=int, help="Quantidade de pessoas")
    args = parser.parse_args()

    try:
        total = ler_centavos(args.total)
        cotas = dividir_conta(total, args.pessoas)
    except ValueError as erro:
        parser.error(str(erro))

    for numero, cota in enumerate(cotas, start=1):
        print(f"Pessoa {numero}: {formatar_reais(cota)}")
    print(f"Total: {formatar_reais(sum(cotas))}")


if __name__ == "__main__":
    main()
