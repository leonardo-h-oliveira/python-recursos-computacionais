import unittest

from bill_split import format_reais, parse_cents, split_bill


class BillSplitTest(unittest.TestCase):
    def test_parses_cents_with_comma_or_dot(self):
        self.assertEqual(parse_cents("10,50"), 1050)
        self.assertEqual(parse_cents("10.5"), 1050)
        self.assertEqual(parse_cents("10"), 1000)

    def test_rejects_invalid_amounts(self):
        for amount in ("0,00", "-1", "1,005", "1.", "1.500,20", "ten"):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                parse_cents(amount)

    def test_remainders_go_first_and_the_total_is_preserved(self):
        shares = split_bill(1000, 3)
        self.assertEqual(shares, [334, 333, 333])
        self.assertEqual(sum(shares), 1000)

    def test_more_people_than_cents(self):
        self.assertEqual(split_bill(2, 4), [1, 1, 0, 0])

    def test_rejects_zero_people(self):
        with self.assertRaises(ValueError):
            split_bill(1000, 0)

    def test_formats_cents(self):
        self.assertEqual(format_reais(5), "R$ 0,05")
