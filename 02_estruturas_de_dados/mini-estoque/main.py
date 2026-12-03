"""Controle didático de estoque: guarda os dados só durante a sessão."""


def cadastrar_produto(estoque, codigo, nome):
    if not codigo or not nome:
        raise ValueError("Informe código e nome.")
    if codigo in estoque:
        raise ValueError("Esse código já existe.")

    estoque[codigo] = {"nome": nome, "quantidade": 0}


def movimentar(estoque, historico, codigo, tipo, quantidade):
    if codigo not in estoque:
        raise ValueError("Produto não encontrado.")
    if tipo not in ("entrada", "saida"):
        raise ValueError("Movimento inválido.")
    if type(quantidade) is not int or quantidade <= 0:
        raise ValueError("A quantidade deve ser um inteiro maior que zero.")

    produto = estoque[codigo]
    saldo_anterior = produto["quantidade"]
    if tipo == "entrada":
        saldo = saldo_anterior + quantidade
    else:
        if quantidade > saldo_anterior:
            raise ValueError("Estoque insuficiente.")
        saldo = saldo_anterior - quantidade

    produto["quantidade"] = saldo
    historico.append(
        {"codigo": codigo, "tipo": tipo, "quantidade": quantidade, "saldo": saldo}
    )
    return saldo


def listar_estoque(estoque):
    if not estoque:
        print("Nenhum produto cadastrado.")
    for codigo, produto in sorted(estoque.items()):
        print(f"{codigo}: {produto['nome']} | {produto['quantidade']} un.")


def listar_historico(historico):
    if not historico:
        print("Nenhum movimento registrado.")
    for movimento in historico:
        print(
            f"{movimento['codigo']} | {movimento['tipo']} | "
            f"{movimento['quantidade']} un. | saldo: {movimento['saldo']} un."
        )


def main():
    estoque = {}
    historico = []

    while True:
        print("\n1 Cadastrar | 2 Entrada | 3 Saída | 4 Estoque | 5 Histórico | 0 Sair")
        opcao = input("Opção: ").strip()

        try:
            if opcao == "1":
                codigo = input("Código: ").strip().upper()
                nome = input("Nome: ").strip()
                cadastrar_produto(estoque, codigo, nome)
                print("Produto cadastrado.")
            elif opcao in ("2", "3"):
                codigo = input("Código: ").strip().upper()
                try:
                    quantidade = int(input("Quantidade inteira: ").strip())
                except ValueError:
                    raise ValueError("Digite uma quantidade inteira.") from None
                tipo = "entrada" if opcao == "2" else "saida"
                saldo = movimentar(estoque, historico, codigo, tipo, quantidade)
                print(f"Movimento registrado. Saldo: {saldo} un.")
            elif opcao == "4":
                listar_estoque(estoque)
            elif opcao == "5":
                listar_historico(historico)
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
