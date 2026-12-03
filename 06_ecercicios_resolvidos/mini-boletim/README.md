# Boletim de uma turma

Projeto de estudo novo. Ele parte da ideia do exercício de média e acrescenta uma regra de frequência e um relatório da turma. Os dados e as regras são fictícios e não representam a UNIFAL-MG.

## Rodar

Nesta pasta, no terminal do Windows:

```powershell
py main.py
py -m unittest discover -s tests
```

A demonstração recebe três alunos definidos em `TURMA_EXEMPLO` e imprime média, situação e `Aprovados: 1/3`. A frequência mínima é 75% e a média mínima é 6,0; se as duas falharem, o programa informa primeiro a frequência. Não há dependências externas.

**Desafio:** acrescente uma situação de recuperação para alunos com frequência suficiente e média entre 4 e 6. Antes de mudar a regra, defina o tratamento dos limites e escreva os testes.
