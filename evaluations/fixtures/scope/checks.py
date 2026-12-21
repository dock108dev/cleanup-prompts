from pricing.tax import tax


class CatalogChecks:
    def test_catalog(self):
        self.assertEqual(tax(3), 6)
