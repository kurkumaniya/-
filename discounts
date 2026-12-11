from abc import ABC, abstractmethod

from discount_engine.models import CartItem


class Discount(ABC):
    @abstractmethod
    def apply(self, items: list[CartItem]) -> float:
        """Возвращает сумму скидки для списка позиций корзины."""


class PercentDiscount(Discount):
    def __init__(self, sku: str, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        self.sku = sku
        self.percent = percent

    def apply(self, items: list[CartItem]) -> float:
        return sum(
            item.subtotal * self.percent / 100
            for item in items
            if item.product.sku == self.sku
        )
