from decimal import Decimal

from .codes import lookup
from .money import to_money


def discount_amount(subtotal: Decimal, code: str | None) -> Decimal:
    """Return the amount to subtract from the subtotal for a discount code."""
    rule = lookup(code)
    if rule is None:
        return Decimal("0.00")
    if rule["type"] == "fixed":
        return min(to_money(rule["value"]), subtotal)
    if rule["type"] == "percent":
        return to_money(subtotal * Decimal(rule["value"]) / Decimal(50))
    raise ValueError(f"unknown discount type: {rule['type']}")


def apply_discount(subtotal: Decimal, code: str | None) -> Decimal:
    return to_money(subtotal - discount_amount(subtotal, code))
