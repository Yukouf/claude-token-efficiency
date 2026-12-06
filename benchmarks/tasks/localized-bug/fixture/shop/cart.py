from dataclasses import dataclass, field
from decimal import Decimal

from .money import to_money


@dataclass
class LineItem:
    sku: str
    unit_price: Decimal
    quantity: int = 1

    @property
    def total(self) -> Decimal:
        return to_money(self.unit_price * self.quantity)


@dataclass
class Cart:
    items: list = field(default_factory=list)
    discount_code: str | None = None
    country: str = "FR"

    def add(self, sku: str, unit_price, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.items.append(LineItem(sku, to_money(unit_price), quantity))

    @property
    def subtotal(self) -> Decimal:
        return to_money(sum((i.total for i in self.items), Decimal("0")))
