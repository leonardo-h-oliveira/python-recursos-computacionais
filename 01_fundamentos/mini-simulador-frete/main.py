"""Simulador didático com tarifas fictícias, em reais."""

from math import isfinite


def calcular_frete(peso_kg, destino, expresso):
    """Aplica a tarifa base e os adicionais, sem ler dados do terminal."""
    if not isfinite(peso_kg) or not 0 < peso_kg <= 20:
        raise ValueError("O peso deve ser maior que zero e de até 20 kg.")

    if destino == "local":
        tarifa = 12
    elif destino == "regional":
        tarifa = 20
    else:
        raise ValueError("Escolha o destino local ou regional.")

    if peso_kg > 5:
        tarifa += 8
    if expresso:
        tarifa += 10

    return tarifa


def main():
    try:
        texto_peso = input("Peso do pacote (kg): ").strip().replace(",", ".")
        try:
            peso_kg = float(texto_peso)
        except ValueError:
            raise ValueError("Digite um peso numérico.") from None

        destino = input("Destino (local/regional): ").strip().lower()
        opcao = input("Entrega expressa (s/n): ").strip().lower()
        if opcao not in ("s", "n"):
            raise ValueError("Responda s ou n para entrega expressa.")

        tarifa = calcular_frete(peso_kg, destino, expresso=(opcao == "s"))
    except ValueError as erro:
        print(f"Erro: {erro}")
        return 1

    valor = f"{tarifa:.2f}".replace(".", ",")
    print(f"Frete simulado: R$ {valor}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
