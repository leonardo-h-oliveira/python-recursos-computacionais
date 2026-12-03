import unittest

from main import TURMA_EXEMPLO, avaliar_aluno, gerar_boletim


class BoletimTest(unittest.TestCase):
    def test_aprova_com_nota_e_frequencia_minimas(self):
        resultado = avaliar_aluno("Ana", [6, 6], 75)
        self.assertEqual(resultado["situacao"], "Aprovado")

    def test_frequencia_baixa_reprova_mesmo_com_nota_alta(self):
        resultado = avaliar_aluno("Bruno", [9, 10], 74)
        self.assertEqual(resultado["situacao"], "Reprovado por frequência")

    def test_nota_baixa_reprova_com_frequencia_suficiente(self):
        resultado = avaliar_aluno("Camila", [4, 6], 90)
        self.assertEqual(resultado["situacao"], "Reprovado por nota")

    def test_lista_de_notas_vazia_e_invalida(self):
        with self.assertRaises(ValueError):
            avaliar_aluno("Ana", [], 90)

    def test_boletim_conta_aprovados(self):
        resultados, aprovados = gerar_boletim(TURMA_EXEMPLO)
        self.assertEqual(len(resultados), 3)
        self.assertEqual(aprovados, 1)
