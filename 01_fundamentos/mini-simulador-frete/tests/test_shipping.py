import unittest

from main import calculate_shipping


class ShippingTest(unittest.TestCase):
    def test_weight_at_threshold_has_no_surcharge(self):
        self.assertEqual(calculate_shipping(5, "local", False), 12)

    def test_combines_weight_and_express_surcharges(self):
        self.assertEqual(calculate_shipping(5.01, "regional", True), 38)

    def test_rejects_weight_outside_range(self):
        for weight in (0, -1, 20.01, float("nan"), float("inf")):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    calculate_shipping(weight, "local", False)

    def test_rejects_unknown_destination(self):
        with self.assertRaises(ValueError):
            calculate_shipping(2, "international", False)
