import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import CSV_EXEMPLO, carregar_eventos, resumir_por_maquina


class ManutencaoTest(unittest.TestCase):
    def test_resumo_da_linha_a(self):
        resumo = resumir_por_maquina(carregar_eventos(CSV_EXEMPLO))
        linha = resumo.set_index("maquina").loc["Linha A"]
        self.assertEqual(linha["eventos"], 4)
        self.assertEqual(linha["falhas"], 2)
        self.assertEqual(linha["parada_total_min"], 20)
        self.assertEqual(linha["taxa_falha_pct"], 50.0)

    def test_maquina_sem_falhas(self):
        resumo = resumir_por_maquina(carregar_eventos(CSV_EXEMPLO))
        self.assertEqual(resumo.set_index("maquina").loc["Linha C", "taxa_falha_pct"], 0)

    def test_csv_sem_coluna_obrigatoria(self):
        with TemporaryDirectory() as pasta:
            csv = Path(pasta) / "eventos.csv"
            csv.write_text("maquina,resultado\nLinha A,normal\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "parada_min"):
                carregar_eventos(csv)

    def test_csv_com_parada_negativa(self):
        with TemporaryDirectory() as pasta:
            csv = Path(pasta) / "eventos.csv"
            csv.write_text("maquina,resultado,parada_min\nLinha A,falha,-1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "parada_min"):
                carregar_eventos(csv)
