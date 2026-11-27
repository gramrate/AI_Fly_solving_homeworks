import unittest
from order import calculate_total
class TestTotal(unittest.TestCase):
 def test_discount(self):
  self.assertEqual(calculate_total([100, 100], 10), 180)
