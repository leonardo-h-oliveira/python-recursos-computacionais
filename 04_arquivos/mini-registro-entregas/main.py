"""Interface de terminal para um registro fictício de entregas."""

import argparse
import csv
from pathlib import Path

from registro import listar_entregas, registrar_entrega


def main():
    parser = argparse.ArgumentParser(description="Registre e liste entregas em CSV.")
    parser.add_argument("--arquivo", type=Path, required=True, help="Caminho do CSV")
    comandos = parser.add_subparsers(dest="comando", required=True)
    adicionar = comandos.add_parser("adicionar", help="Inclui uma entrega fictícia")
    adicionar.add_argument("data", help="Data no formato AAAA-MM-DD")
    adicionar.add_argument("pedido", help="Identificador fictício do pedido")
    adicionar.add_argument("bairro", help="Bairro de exemplo")
    comandos.add_parser("listar", help="Mostra as entregas já gravadas")
    args = parser.parse_args()

    try:
        if args.comando == "adicionar":
            if args.arquivo.resolve() == Path(__file__).with_name("exemplo.csv").resolve():
                parser.error("O exemplo é apenas para leitura. Escolha outro CSV para gravar.")
            registrar_entrega(args.arquivo, args.data, args.pedido, args.bairro)
            print(f"Pedido {args.pedido.strip()} registrado.")
        else:
            entregas = listar_entregas(args.arquivo)
            if not entregas:
                print("Nenhuma entrega registrada.")
            for entrega in entregas:
                print(f"{entrega['data']} | {entrega['pedido']} | {entrega['bairro']}")
    except (OSError, ValueError, csv.Error) as erro:
        parser.error(str(erro))


if __name__ == "__main__":
    main()
