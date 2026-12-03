# Python Computational Resources

Python scripts and examples from tutoring for **Computational Resources I, II, and III at UNIFAL-MG**. The original Portuguese exercises and their paths are preserved. The `mini-...` folders contain newer practice projects with fictional data, not original tutoring assignments. Their public folder paths are unchanged.

## Mini-projects

| Topic | Project | What to practice |
| --- | --- | --- |
| Fundamentals | [Shipping Cost Simulator](01_fundamentos/mini-simulador-frete/) | Numeric types, conditionals, and input validation |
| Data structures | [Inventory Tracker](02_estruturas_de_dados/mini-estoque/) | Dictionaries, lists, and inventory movements |
| Functions and modules | [Bill Splitter](03_funcoes_modularizacao/mini-rateio/) | Separating program logic from the terminal and splitting integer cents |
| Files | [Delivery Log](04_arquivos/mini-registro-entregas/) | Reading and appending CSV records |
| Worked exercises | [Class Report Card](06_ecercicios_resolvidos/mini-boletim/) | Grade averages, attendance rules, and counting |
| Introduction to data | [Maintenance Event Analysis](07_intro_dados/mini-analise-manutencao/) | Validating CSV input and grouping events with pandas |

## Run the projects

Open a project folder and follow its README. The first five use only the Python standard library. Maintenance Event Analysis requires pandas, which you can install in a virtual environment using the instructions in its README.

Run all available suites from the repository root:

```text
python run_tests.py
```

On Windows, use `py` if that is how you start Python. To run the maintenance suite, use the same interpreter where you installed pandas; otherwise the runner skips it. The projects run independently and do not require a database, an external account, or real data.

## Extend a project

Choose a project and try the exercise at the end of its README. Write a test, verify the change in the terminal, and explain what you changed and how you verified it in a pull request.
