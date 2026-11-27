import unittest

from order import calculate_total


class TestEdges(unittest.TestCase):
    def test_full_discount(self):
        self.assertEqual(calculate_total([50, 50], 100), 0)

    def test_zero_discount(self):
        self.assertEqual(calculate_total([50, 50], 0), 100)

    def test_reject_negative(self):
        with self.assertRaises(ValueError):
            calculate_total([100], -1)

    def test_reject_above_100(self):
        with self.assertRaises(ValueError):
            calculate_total([100], 101)