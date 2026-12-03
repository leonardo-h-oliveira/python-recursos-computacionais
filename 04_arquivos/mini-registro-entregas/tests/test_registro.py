import tempfile
import unittest
from pathlib import Path

from registro import listar_entregas, registrar_entrega


class TestRegistro(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.caminho = Path(pasta.name) / "entregas.csv"

    def test_arquivo_ausente_e_uma_lista_vazia(self):
        self.assertEqual(listar_entregas(self.caminho), [])

    def test_dois_registros_e_um_cabecalho(self):
        registrar_entrega(self.caminho, "2026-12-01", "E-001", "Jardim, setor 1")
        registrar_entrega(self.caminho, "2026-12-02", "E-002", "São João")

        entregas = listar_entregas(self.caminho)
        self.assertEqual([entrega["pedido"] for entrega in entregas], ["E-001", "E-002"])
        self.assertEqual(entregas[0]["bairro"], "Jardim, setor 1")
        self.assertEqual(entregas[1]["bairro"], "São João")
        self.assertEqual(self.caminho.read_text(encoding="utf-8").count("data,pedido,bairro"), 1)

    def test_data_invalida_nao_cria_arquivo(self):
        for data in ("2026-02-30", "20261201"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                registrar_entrega(self.caminho, data, "E-001", "Centro")
        self.assertFalse(self.caminho.exists())

    def test_pedido_duplicado_nao_modifica_arquivo(self):
        registrar_entrega(self.caminho, "2026-12-01", "E-001", "Centro")
        anterior = self.caminho.read_bytes()
        with self.assertRaises(ValueError):
            registrar_entrega(self.caminho, "2026-12-02", "E-001", "Bairro Novo")
        self.assertEqual(self.caminho.read_bytes(), anterior)

    def test_cabecalho_invalido_nao_modifica_arquivo(self):
        self.caminho.write_text("nome,telefone\n", encoding="utf-8")
        anterior = self.caminho.read_bytes()
        with self.assertRaises(ValueError):
            registrar_entrega(self.caminho, "2026-12-02", "E-001", "Bairro Novo")
        self.assertEqual(self.caminho.read_bytes(), anterior)

    def test_arquivo_editado_sem_quebra_final(self):
        self.caminho.write_text("data,pedido,bairro\n2026-12-01,E-001,Centro", encoding="utf-8")
        registrar_entrega(self.caminho, "2026-12-02", "E-002", "Bairro Novo")
        self.assertEqual(len(listar_entregas(self.caminho)), 2)
