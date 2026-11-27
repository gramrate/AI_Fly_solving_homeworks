import unittest
from order import calculate_total


class TestValidation(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(calculate_total([50, 50], 0), 100)

    def test_hundred(self):
        self.assertEqual(calculate_total([50, 50], 100), 0)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total([100], -1)

    def test_over_hundred_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total([100], 101)