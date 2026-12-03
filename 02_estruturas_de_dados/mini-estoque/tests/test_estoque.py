import unittest

from main import cadastrar_produto, movimentar


class TestEstoque(unittest.TestCase):
    def setUp(self):
        self.estoque = {}
        self.historico = []
        cadastrar_produto(self.estoque, "P01", "Caneta")

    def test_entrada_e_saida_atualizam_saldo_e_historico(self):
        self.assertEqual(movimentar(self.estoque, self.historico, "P01", "entrada", 5), 5)
        self.assertEqual(movimentar(self.estoque, self.historico, "P01", "saida", 2), 3)
        self.assertEqual(self.estoque["P01"]["quantidade"], 3)
        self.assertEqual([item["saldo"] for item in self.historico], [5, 3])

    def test_saida_sem_saldo_nao_muda_dados(self):
        with self.assertRaises(ValueError):
            movimentar(self.estoque, self.historico, "P01", "saida", 1)
        self.assertEqual(self.estoque["P01"]["quantidade"], 0)
        self.assertEqual(self.historico, [])

    def test_rejeita_codigo_duplicado(self):
        with self.assertRaises(ValueError):
            cadastrar_produto(self.estoque, "P01", "Lápis")
        self.assertEqual(self.estoque["P01"]["nome"], "Caneta")

    def test_rejeita_codigo_desconhecido_e_quantidade_invalida(self):
        for codigo, quantidade in (("X", 1), ("P01", 0), ("P01", -1), ("P01", 1.5)):
            with self.subTest(codigo=codigo, quantidade=quantidade):
                with self.assertRaises(ValueError):
                    movimentar(self.estoque, self.historico, codigo, "entrada", quantidade)
        self.assertEqual(self.historico, [])
