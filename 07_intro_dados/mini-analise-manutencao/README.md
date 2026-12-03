# Análise de eventos de manutenção

Projeto de estudo novo com dados sintéticos. Não usa dados nem resultados do TCC. O programa valida um CSV, agrupa eventos por máquina e calcula contagem, falhas observadas, tempo de parada e percentual de eventos com falha.

## Rodar

Nesta pasta, no terminal do Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

Sem argumento, a demonstração usa `eventos.csv`. Você pode passar outro arquivo: `python main.py caminho.csv`. O cabeçalho deve conter `maquina,resultado,parada_min`; o resultado de cada evento deve ser `normal` ou `falha`. Na linha A do exemplo, são quatro eventos, duas falhas, 20 minutos de parada e 50% de eventos com falha. Esse percentual descreve a amostra, não prevê falhas futuras.

**Desafio:** acrescente uma opção para ordenar por tempo de parada, sem alterar o arquivo de entrada. Escreva um teste com duas máquinas antes de implementar.
