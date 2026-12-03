"""Boletim de uma turma fictícia, com notas e resultados por aluno."""

NOTA_MINIMA = 6.0
FREQUENCIA_MINIMA = 75
TURMA_EXEMPLO = [
    {"nome": "Ana", "notas": [8.0, 7.5], "frequencia": 92},
    {"nome": "Bruno", "notas": [9.0, 8.0], "frequencia": 70},
    {"nome": "Camila", "notas": [4.0, 6.0], "frequencia": 88},
]


def avaliar_aluno(nome, notas, frequencia):
    """Classifica primeiro por frequência, depois pela média de notas."""
    nome = nome.strip()
    if not nome:
        raise ValueError("Informe o nome do aluno.")
    if not notas or any(not 0 <= nota <= 10 for nota in notas):
        raise ValueError("Informe ao menos uma nota, com valores de 0 a 10.")
    if not 0 <= frequencia <= 100:
        raise ValueError("A frequência deve estar entre 0 e 100.")

    media = sum(notas) / len(notas)
    if frequencia < FREQUENCIA_MINIMA:
        situacao = "Reprovado por frequência"
    elif media < NOTA_MINIMA:
        situacao = "Reprovado por nota"
    else:
        situacao = "Aprovado"

    return {"nome": nome, "media": media, "situacao": situacao}


def gerar_boletim(turma):
    resultados = [avaliar_aluno(**aluno) for aluno in turma]
    aprovados = sum(aluno["situacao"] == "Aprovado" for aluno in resultados)
    return resultados, aprovados


def main():
    resultados, aprovados = gerar_boletim(TURMA_EXEMPLO)
    print("Boletim da turma fictícia")
    for aluno in resultados:
        print(f'{aluno["nome"]}: {aluno["media"]:.2f} | {aluno["situacao"]}')
    print(f"Aprovados: {aprovados}/{len(resultados)}")


if __name__ == "__main__":
    main()
