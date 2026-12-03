"""Resume eventos fictícios de manutenção com Pandas."""

import argparse
from math import isfinite
from pathlib import Path

import pandas as pd

COLUNAS = {"maquina", "resultado", "parada_min"}
RESULTADOS = {"normal", "falha"}
CSV_EXEMPLO = Path(__file__).with_name("eventos.csv")


def carregar_eventos(caminho):
    dados = pd.read_csv(caminho, dtype={"maquina": "string", "resultado": "string"})
    faltantes = COLUNAS - set(dados.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes: {', '.join(sorted(faltantes))}.")
    if dados.empty:
        raise ValueError("O CSV não contém eventos.")

    dados = dados.copy()
    dados["maquina"] = dados["maquina"].str.strip()
    if dados["maquina"].isna().any() or (dados["maquina"] == "").any():
        raise ValueError("Todo evento precisa ter uma máquina.")
    if not dados["resultado"].isin(RESULTADOS).all():
        raise ValueError("O resultado precisa ser normal ou falha.")

    minutos = pd.to_numeric(dados["parada_min"], errors="coerce")
    if minutos.isna().any() or not minutos.map(isfinite).all() or (minutos < 0).any():
        raise ValueError("parada_min precisa conter números finitos e não negativos.")
    dados["parada_min"] = minutos
    return dados


def resumir_por_maquina(dados):
    """Conta eventos e falhas, soma paradas e calcula a taxa por máquina."""
    dados_com_falha = dados.assign(falha=dados["resultado"].eq("falha"))
    resumo = dados_com_falha.groupby("maquina", as_index=False).agg(
        eventos=("resultado", "size"),
        falhas=("falha", "sum"),
        parada_total_min=("parada_min", "sum"),
    )
    resumo["taxa_falha_pct"] = (resumo["falhas"] / resumo["eventos"] * 100).round(1)
    return resumo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=CSV_EXEMPLO)
    argumentos = parser.parse_args()
    try:
        resumo = resumir_por_maquina(carregar_eventos(argumentos.csv))
    except (OSError, ValueError) as erro:
        parser.exit(1, f"Erro: {erro}\n")
    print(resumo.to_string(index=False))


if __name__ == "__main__":
    main()
