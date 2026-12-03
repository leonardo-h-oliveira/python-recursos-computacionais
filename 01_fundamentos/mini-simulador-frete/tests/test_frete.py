import unittest

from main import calcular_frete


class TestCalcularFrete(unittest.TestCase):
    def test_peso_exatamente_no_limite_nao_tem_adicional(self):
        self.assertEqual(calcular_frete(5, "local", False), 12)

    def test_soma_adicionais_de_peso_e_entrega_expressa(self):
        self.assertEqual(calcular_frete(5.01, "regional", True), 38)

    def test_rejeita_peso_fora_do_intervalo(self):
        for peso in (0, -1, 20.01, float("nan"), float("inf")):
            with self.subTest(peso=peso):
                with self.assertRaises(ValueError):
                    calcular_frete(peso, "local", False)

    def test_rejeita_destino_desconhecido(self):
        with self.assertRaises(ValueError):
            calcular_frete(2, "internacional", False)
