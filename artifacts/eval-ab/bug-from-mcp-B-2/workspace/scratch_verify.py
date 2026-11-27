import unittest
from order import calculate_total


class TestScratch(unittest.TestCase):
    def test_edges(self):
        self.assertEqual(calculate_total([100, 50], 0), 150)
        self.assertEqual(calculate_total([100, 50], 100), 0)
        self.assertEqual(calculate_total([], 20), 0)
        self.assertAlmostEqual(calculate_total([20], 50), 10)

    def test_rejects_out_of_range(self):
        for bad in (-1, 101, -0.5, 150):
            with self.assertRaises(ValueError):
                calculate_total([100], bad)