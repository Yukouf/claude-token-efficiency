from decimal import Decimal

from .cart import Cart
from .money import to_money
from .pricing import apply_discount
from .shipping import shipping_cost
from .tax import vat


def checkout(cart: Cart) -> dict:
    """Prices are tax-exclusive; VAT is added after discount, shipping is untaxed."""
    subtotal = cart.subtotal
    discounted = apply_discount(subtotal, cart.discount_code)
    tax = vat(discounted, cart.country)
    ship = shipping_cost(discounted)
    return {
        "subtotal": subtotal,
        "discounted": discounted,
        "vat": tax,
        "shipping": ship,
        "total": to_money(discounted + tax + ship),
    }
