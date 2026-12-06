from decimal import Decimal

FREE_SHIPPING_FROM = Decimal("60.00")
FLAT_RATE = Decimal("4.90")


def shipping_cost(amount_after_discount: Decimal) -> Decimal:
    if amount_after_discount >= FREE_SHIPPING_FROM:
        return Decimal("0.00")
    return FLAT_RATE
