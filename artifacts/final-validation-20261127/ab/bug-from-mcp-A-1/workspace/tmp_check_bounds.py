import unittest
from order import calculate_total


class TestBoundaries(unittest.TestCase):
    def test_zero_percent(self):
        self.assertEqual(calculate_total([100, 100], 0), 200)

    def test_full_percent(self):
        self.assertEqual(calculate_total([100, 50], 100), 0)

    def test_empty(self):
        self.assertEqual(calculate_total([], 10), 0)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            calculate_total([100], 101)
        with self.assertRaises(ValueError):
            calculate_total([100], -1)


if __name__ == "__main__":
    unittest.main()