# Mini-simulador de frete

Prática de fundamentos: leia texto no terminal, converta peso para número e use condições para montar uma tarifa **fictícia**. Não é cotação de transportadora.

| Regra | Valor |
| --- | ---: |
| Destino local | R$ 12,00 |
| Destino regional | R$ 20,00 |
| Pacote com mais de 5 kg | + R$ 8,00 |
| Entrega expressa | + R$ 10,00 |

O peso deve ser positivo e de até 20 kg. O programa aceita ponto ou vírgula como separador decimal.

**Exemplo:** nesta pasta, rode `py main.py` e informe, nesta ordem, `5,5`, `regional` e `s`. A saída deve ser `Frete simulado: R$ 38,00`.

**Testes:** `py -B -m unittest discover -s tests -v`. Em Linux ou macOS, substitua `py` por `python3`.

**Desafio:** adicione um destino nacional com tarifa base de R$ 30,00. Escreva um teste para provar que um pacote nacional de 5 kg usa só a tarifa base quando a entrega não é expressa.
