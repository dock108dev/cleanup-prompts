import unittest

from rates import RATE


class Checkout(unittest.TestCase):
    def test_positive(self):
        self.assertGreater(RATE, 0)
