"""Leitura e gravação de entregas fictícias em um arquivo CSV."""

import csv
from datetime import date


CAMPOS = ("data", "pedido", "bairro")
STATUS_CABECALHO_INVALIDO = "O CSV precisa começar com o cabeçalho data,pedido,bairro."


def listar_entregas(caminho):
    """Retorna uma lista de dicionários. Arquivo ainda não criado é lista vazia."""
    try:
        arquivo = caminho.open(encoding="utf-8", newline="")
    except FileNotFoundError:
        return []

    with arquivo:
        leitor = csv.DictReader(arquivo, strict=True)
        if leitor.fieldnames is None:
            return []
        if tuple(leitor.fieldnames) != CAMPOS:
            raise ValueError(STATUS_CABECALHO_INVALIDO)

        entregas = []
        for linha in leitor:
            if None in linha or any(not linha[campo] for campo in CAMPOS):
                raise ValueError(f"Linha CSV incompleta ou fora do padrão: {leitor.line_num}.")
            entregas.append(linha)
        return entregas


def registrar_entrega(caminho, data, pedido, bairro):
    """Valida a entrada e acrescenta a entrega sem sobrescrever registros."""
    try:
        data_validada = date.fromisoformat(data)
    except ValueError:
        raise ValueError("Informe uma data válida no formato AAAA-MM-DD.") from None
    if data_validada.isoformat() != data:
        raise ValueError("Informe uma data válida no formato AAAA-MM-DD.")

    pedido = pedido.strip()
    bairro = bairro.strip()
    if not pedido or not bairro:
        raise ValueError("Pedido e bairro são obrigatórios.")

    entregas = listar_entregas(caminho)
    if any(entrega["pedido"] == pedido for entrega in entregas):
        raise ValueError(f"O pedido {pedido} já está no arquivo.")

    precisa_cabecalho = not caminho.exists() or caminho.stat().st_size == 0
    # O modo append não inclui quebra antes da linha se o CSV não terminar com uma.
    precisa_quebra = False
    if not precisa_cabecalho:
        with caminho.open("rb") as arquivo:
            arquivo.seek(-1, 2)
            precisa_quebra = arquivo.read(1) != b"\n"

    with caminho.open("a", encoding="utf-8", newline="") as arquivo:
        if precisa_quebra:
            arquivo.write("\n")
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        if precisa_cabecalho:
            escritor.writeheader()
        escritor.writerow({"data": data, "pedido": pedido, "bairro": bairro})
