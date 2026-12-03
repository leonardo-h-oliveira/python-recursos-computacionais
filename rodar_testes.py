"""Roda cada suíte de miniprojeto em um processo separado."""

from importlib.util import find_spec
from pathlib import Path
import subprocess
import sys

RAIZ = Path(__file__).resolve().parent
PROJETOS = [
    ("01_fundamentos/mini-simulador-frete", False),
    ("02_estruturas_de_dados/mini-estoque", False),
    ("03_funcoes_modularizacao/mini-rateio", False),
    ("04_arquivos/mini-registro-entregas", False),
    ("06_ecercicios_resolvidos/mini-boletim", False),
    ("07_intro_dados/mini-analise-manutencao", True),
]


def main():
    falhas = []
    for caminho, precisa_pandas in PROJETOS:
        if precisa_pandas and find_spec("pandas") is None:
            print(f"Pulando {caminho}: Pandas não está instalado neste Python.", flush=True)
            continue

        print(f"\nTestando {caminho}", flush=True)
        resultado = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
            cwd=RAIZ / caminho,
            check=False,
        )
        if resultado.returncode:
            falhas.append(caminho)

    if falhas:
        print("Projetos com falha:", ", ".join(falhas))
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
