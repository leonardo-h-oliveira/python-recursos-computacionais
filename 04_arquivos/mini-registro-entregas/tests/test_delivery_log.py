import tempfile
import unittest
from pathlib import Path

from delivery_log import list_deliveries, register_delivery


class DeliveryLogTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "deliveries.csv"

    def test_missing_file_returns_an_empty_list(self):
        self.assertEqual(list_deliveries(self.path), [])

    def test_two_rows_share_one_header(self):
        register_delivery(self.path, "2026-12-01", "E-001", "Gardens, sector 1")
        register_delivery(self.path, "2026-12-02", "E-002", "São João")

        deliveries = list_deliveries(self.path)
        self.assertEqual([delivery["order_id"] for delivery in deliveries], ["E-001", "E-002"])
        self.assertEqual(deliveries[0]["neighborhood"], "Gardens, sector 1")
        self.assertEqual(deliveries[1]["neighborhood"], "São João")
        self.assertEqual(self.path.read_text(encoding="utf-8").count("date,order_id,neighborhood"), 1)

    def test_invalid_date_does_not_create_a_file(self):
        for delivery_date in ("2026-02-30", "20261201"):
            with self.subTest(delivery_date=delivery_date), self.assertRaises(ValueError):
                register_delivery(self.path, delivery_date, "E-001", "Downtown")
        self.assertFalse(self.path.exists())

    def test_duplicate_order_does_not_change_file(self):
        register_delivery(self.path, "2026-12-01", "E-001", "Downtown")
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            register_delivery(self.path, "2026-12-02", "E-001", "Oak Gardens")
        self.assertEqual(self.path.read_bytes(), before)

    def test_invalid_header_does_not_change_file(self):
        self.path.write_text("name,phone\n", encoding="utf-8")
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            register_delivery(self.path, "2026-12-02", "E-001", "Oak Gardens")
        self.assertEqual(self.path.read_bytes(), before)

    def test_existing_file_without_final_line_break(self):
        self.path.write_text("date,order_id,neighborhood\n2026-12-01,E-001,Downtown", encoding="utf-8")
        register_delivery(self.path, "2026-12-02", "E-002", "Oak Gardens")
        self.assertEqual(len(list_deliveries(self.path)), 2)
