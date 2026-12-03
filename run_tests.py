"""Run each mini-project's test suite in a separate Python process."""

from importlib.util import find_spec
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROJECTS = [
    ("01_fundamentos/mini-simulador-frete", False),
    ("02_estruturas_de_dados/mini-estoque", False),
    ("03_funcoes_modularizacao/mini-rateio", False),
    ("04_arquivos/mini-registro-entregas", False),
    ("06_ecercicios_resolvidos/mini-boletim", False),
    ("07_intro_dados/mini-analise-manutencao", True),
]


def main():
    failures = []
    for path, needs_pandas in PROJECTS:
        if needs_pandas and find_spec("pandas") is None:
            print(f"Skipping {path}: pandas is not installed for this Python interpreter.", flush=True)
            continue

        print(f"\nTesting {path}", flush=True)
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
            cwd=ROOT / path,
            check=False,
        )
        if result.returncode:
            failures.append(path)

    if failures:
        print("Projects with test failures:", ", ".join(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
