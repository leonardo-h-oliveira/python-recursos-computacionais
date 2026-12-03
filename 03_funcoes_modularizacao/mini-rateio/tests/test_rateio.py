import unittest

from rateio import dividir_conta, formatar_reais, ler_centavos


class TestRateio(unittest.TestCase):
    def test_ler_centavos_com_virgula_ou_ponto(self):
        self.assertEqual(ler_centavos("10,50"), 1050)
        self.assertEqual(ler_centavos("10.5"), 1050)
        self.assertEqual(ler_centavos("10"), 1000)

    def test_rejeitar_valor_invalido(self):
        for valor in ("0,00", "-1", "1,005", "1.", "1.500,20", "dez"):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                ler_centavos(valor)

    def test_restos_vem_primeiro_e_a_soma_nao_muda(self):
        cotas = dividir_conta(1000, 3)
        self.assertEqual(cotas, [334, 333, 333])
        self.assertEqual(sum(cotas), 1000)

    def test_mais_pessoas_do_que_centavos(self):
        self.assertEqual(dividir_conta(2, 4), [1, 1, 0, 0])

    def test_rejeitar_quantidade_zero(self):
        with self.assertRaises(ValueError):
            dividir_conta(1000, 0)

    def test_formatar_centavos(self):
        self.assertEqual(formatar_reais(5), "R$ 0,05")
