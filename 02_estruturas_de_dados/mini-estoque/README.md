# Mini-estoque

Prática de estruturas de dados: um **dicionário** guarda produtos por código, e uma **lista** guarda movimentos em ordem. Os dados começam vazios e desaparecem ao fechar o programa.

- Produtos precisam de código e nome; códigos não se repetem.
- Um produto começa com saldo zero. Entradas aumentam o saldo e saídas o reduzem.
- Só são aceitas quantidades inteiras positivas. Uma saída acima do saldo não altera o estoque nem o histórico.

**Exemplo:** nesta pasta, rode `py main.py`.

1. Opção `1`: cadastre o código `P01` com nome `Caneta`.
2. Opção `2`: informe `P01` e registre a entrada de `5`.
3. Opção `3`: informe `P01` e registre a saída de `2`.
4. Opção `4`: confira `P01: Caneta | 3 un.`. A opção `5` mostra os dois movimentos.

**Testes:** `py -B -m unittest discover -s tests -v`. Em Linux ou macOS, substitua `py` por `python3`.

**Desafio:** crie uma opção de estoque baixo que liste apenas produtos com saldo menor que 3. Teste as quantidades 2 e 3 para verificar a diferença entre menor e menor ou igual.
