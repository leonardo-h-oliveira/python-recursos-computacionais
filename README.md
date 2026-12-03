# Python Recursos Computacionais

Scripts e exemplos de Python das monitorias de **Recursos Computacionais I, II e III da UNIFAL-MG**. Os exercícios anteriores foram mantidos. As pastas `mini-...` contêm **projetos novos de estudo**, com dados fictícios, não atividades originais da monitoria.

## Miniprojetos

| Tema | Projeto | O que praticar |
| --- | --- | --- |
| Fundamentos | [Simulador de frete](01_fundamentos/mini-simulador-frete/) | Tipos numéricos, condicionais e validação |
| Estruturas de dados | [Controle de estoque](02_estruturas_de_dados/mini-estoque/) | Dicionários, listas e movimentação de estoque |
| Funções e módulos | [Rateio de despesas](03_funcoes_modularizacao/mini-rateio/) | Separar regras da interface e distribuir centavos |
| Arquivos | [Registro de entregas](04_arquivos/mini-registro-entregas/) | Ler e escrever CSV e recuperar registros |
| Exercícios resolvidos | [Boletim de uma turma](06_ecercicios_resolvidos/mini-boletim/) | Notas, frequência, condições e contagem |
| Introdução a dados | [Análise de manutenção](07_intro_dados/mini-analise-manutencao/) | Validar CSV e agrupar eventos por máquina com Pandas |

## Como rodar

Abra a pasta de um projeto e siga o README dele. Os cinco primeiros usam apenas a biblioteca padrão. Para a análise de manutenção, instale as dependências no ambiente virtual indicado no README.

Para rodar as suítes a partir da raiz (a análise de manutenção é pulada se o Pandas não estiver no interpretador que executa o comando):

```powershell
py rodar_testes.py
```

Os projetos são independentes. Nenhum precisa de banco, conta externa ou dados reais.

## Como evoluir

Escolha um projeto e implemente o desafio no fim do README dele. Comece pelo teste, confirme a mudança no terminal e descreva no seu PR o que mudou e como você conferiu.
