"""Acceptance tests kept outside the agent's workspace. WORKSPACE env var points at it."""
import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.environ["WORKSPACE"])

from shop import Cart, checkout  # noqa: E402
from shop.pricing import apply_discount, discount_amount  # noqa: E402


class HiddenTest(unittest.TestCase):
    def test_reported_case(self):
        self.assertEqual(apply_discount(Decimal("50.00"), "WELCOME10"), Decimal("45.00"))

    def test_twenty_percent(self):
        self.assertEqual(discount_amount(Decimal("80.00"), "spring20"), Decimal("16.00"))

    def test_fixed_unchanged(self):
        self.assertEqual(discount_amount(Decimal("3.00"), "FIVEOFF"), Decimal("3.00"))

    def test_unknown_code(self):
        self.assertEqual(apply_discount(Decimal("50.00"), "NOPE"), Decimal("50.00"))

    def test_end_to_end(self):
        cart = Cart(discount_code="WELCOME10", country="FR")
        cart.add("book", "25.00", 2)
        r = checkout(cart)
        self.assertEqual(r["discounted"], Decimal("45.00"))
        self.assertEqual(r["vat"], Decimal("9.00"))
        self.assertEqual(r["total"], Decimal("58.90"))


if __name__ == "__main__":
    unittest.main()
