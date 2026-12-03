import unittest

from main import record_movement, register_product


class InventoryTest(unittest.TestCase):
    def setUp(self):
        self.inventory = {}
        self.history = []
        register_product(self.inventory, "P01", "Pen")

    def test_movements_update_balance_and_history(self):
        self.assertEqual(record_movement(self.inventory, self.history, "P01", "inbound", 5), 5)
        self.assertEqual(record_movement(self.inventory, self.history, "P01", "outbound", 2), 3)
        self.assertEqual(self.inventory["P01"]["quantity"], 3)
        self.assertEqual([item["balance"] for item in self.history], [5, 3])

    def test_insufficient_stock_does_not_change_data(self):
        with self.assertRaises(ValueError):
            record_movement(self.inventory, self.history, "P01", "outbound", 1)
        self.assertEqual(self.inventory["P01"]["quantity"], 0)
        self.assertEqual(self.history, [])

    def test_rejects_duplicate_code(self):
        with self.assertRaises(ValueError):
            register_product(self.inventory, "P01", "Pencil")
        self.assertEqual(self.inventory["P01"]["name"], "Pen")

    def test_rejects_unknown_code_and_invalid_quantity(self):
        for code, quantity in (("X", 1), ("P01", 0), ("P01", -1), ("P01", 1.5)):
            with self.subTest(code=code, quantity=quantity):
                with self.assertRaises(ValueError):
                    record_movement(self.inventory, self.history, code, "inbound", quantity)
        self.assertEqual(self.history, [])
