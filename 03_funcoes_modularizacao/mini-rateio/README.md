# Mini Rateio

Divide uma conta entre pessoas em partes que somam exatamente o valor informado. Exercita funções, importações e a separação entre regras e entrada/saída.

## Como usar

Na pasta deste projeto, com Python 3, execute:

```text
python main.py 10,00 3
```

Entrada: total positivo em reais (com vírgula ou ponto e no máximo duas casas decimais, sem separador de milhar) e quantidade inteira positiva de pessoas.

Saída:

```text
Pessoa 1: R$ 3,34
Pessoa 2: R$ 3,33
Pessoa 3: R$ 3,33
Total: R$ 10,00
```

Em vez de dividir números com vírgula, `rateio.py` usa centavos inteiros. O `divmod` calcula o valor de cada cota e os centavos que sobram; as primeiras pessoas recebem um centavo extra cada. Se houver menos centavos que pessoas, algumas cotas ficam zeradas. `main.py` lê os argumentos e imprime o resultado.

## Testes

```text
python -B -m unittest discover -s tests
```

No Windows, substitua `python` por `py` se esse for o comando da sua instalação.

## Faça você

Aceite uma lista de nomes na ordem em que a conta será dividida e mostre cada nome ao lado do valor. Preserve a função de divisão e teste um caso com sobra de dois centavos.
