import hashlib
from pathlib import Path
import unittest

from checks import CatalogChecks
from helpers import price
from pricing.tax import tax


class Catalog(CatalogChecks, unittest.TestCase):
    pass


class Mobile(unittest.TestCase):
    def test_price(self):
        self.assertEqual(price(), 3)


class Web(unittest.TestCase):
    def test_price(self):
        self.assertEqual(price(), 3)


class Rates(unittest.TestCase):
    pass


def rate_case(amount, expected):
    def check(self):
        self.assertEqual(tax(amount), expected)
    return check


for amount, expected in ((1, 2), (2, 4)):
    setattr(Rates, f"test_tax[{amount}]", rate_case(amount, expected))


class Misc(unittest.TestCase):
    def test_digest(self):
        self.assertEqual(hashlib.sha256(Path("sample.md").read_bytes()).hexdigest(),
                         "17b94f0be8b5f466625c4cf5fcb22fca38755317ecefa928a40fbfaf68340c02")

    @unittest.skip("device unavailable")
    def test_device(self):
        self.assertTrue(Path("device").exists())

    def test_health(self):
        self.assertEqual(2 + 2, 4)
