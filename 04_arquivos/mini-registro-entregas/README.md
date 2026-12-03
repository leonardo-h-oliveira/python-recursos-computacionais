# Mini Registro de Entregas

Cadastra e lista entregas fictícias em um CSV. Exercita `with`, leitura, gravação no modo de acréscimo e validação de dados.

## Como usar

Na pasta deste projeto, com Python 3:

```text
python main.py --arquivo exemplo.csv listar
```

A saída mostra uma entrega por linha:

```text
2026-12-01 | E-001 | Centro
2026-12-02 | E-002 | Jardim das Flores
```

Para gravar, use **outro arquivo**. O exemplo é protegido contra gravação pelo programa:

```text
python main.py --arquivo treino.csv adicionar 2026-12-03 E-003 "Jardim, setor 1"
python main.py --arquivo treino.csv listar
```

Entrada ao cadastrar: data em `AAAA-MM-DD`, código único do pedido e bairro. O programa cria o cabeçalho `data,pedido,bairro` no primeiro cadastro e não substitui os registros anteriores. O módulo `csv` põe aspas quando um campo contém vírgula. Use dados fictícios, sem nomes, telefones ou endereços de clientes.

## Testes

```text
python -B -m unittest discover -s tests
```

Os testes escrevem apenas em diretórios temporários, não em `exemplo.csv`. No Windows, substitua `python` por `py` se esse for o comando da sua instalação.

## Faça você

Adicione o filtro opcional `listar --bairro Centro`. Planeje um teste para um bairro que existe e outro para um bairro que não aparece no arquivo.
