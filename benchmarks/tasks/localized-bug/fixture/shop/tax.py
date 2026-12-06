from decimal import Decimal

from .money import to_money

VAT_RATES = {"FR": Decimal("0.20"), "DE": Decimal("0.19"), "LU": Decimal("0.17")}


def vat(amount: Decimal, country: str) -> Decimal:
    return to_money(amount * VAT_RATES.get(country, Decimal("0")))
