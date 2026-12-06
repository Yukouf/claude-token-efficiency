import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from shop import Cart, checkout  # noqa: E402


class CheckoutTest(unittest.TestCase):
    def test_no_code(self):
        cart = Cart()
        cart.add("mug", "12.50", 2)
        self.assertEqual(checkout(cart)["discounted"], Decimal("25.00"))

    def test_fixed_code(self):
        cart = Cart(discount_code="FIVEOFF")
        cart.add("mug", "12.50", 2)
        self.assertEqual(checkout(cart)["discounted"], Decimal("20.00"))

    def test_free_shipping_threshold(self):
        cart = Cart()
        cart.add("lamp", "60.00")
        self.assertEqual(checkout(cart)["shipping"], Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
