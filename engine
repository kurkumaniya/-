from discount_engine.discounts import Discount
from discount_engine.models import CartItem


class DiscountEngine:
    def __init__(self, discounts: list[Discount] | None = None):
        self.discounts = discounts or []

    def calculate_total(self, items: list[CartItem]) -> float:
        subtotal = sum(item.subtotal for item in items)
        discount_total = sum(d.apply(items) for d in self.discounts)
        return round(max(subtotal - discount_total, 0.0), 2)
