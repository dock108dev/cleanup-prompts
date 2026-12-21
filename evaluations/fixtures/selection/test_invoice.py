import unittest

from rates import RATE


class Invoice(unittest.TestCase):
    def test_cap(self):
        self.assertLessEqual(RATE, 5)
