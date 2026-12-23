import pytest

from discount_engine.discounts import PercentDiscount
from discount_engine.engine import DiscountEngine
from discount_engine.models import CartItem, Product


BOOK = Product(sku="A1", name="Книга", price=1000.0)
PEN = Product(sku="B2", name="Ручка", price=100.0)


def test_no_discounts_returns_subtotal():
    cart = [CartItem(product=BOOK, quantity=2)]
    assert DiscountEngine().calculate_total(cart) == 2000.0


def test_percent_discount_applies_to_matching_sku():
    cart = [CartItem(product=BOOK, quantity=3)]
    engine = DiscountEngine([PercentDiscount(sku="A1", percent=10)])
    assert engine.calculate_total(cart) == 2700.0


def test_percent_discount_ignores_other_skus():
    cart = [CartItem(product=PEN, quantity=5)]
    engine = DiscountEngine([PercentDiscount(sku="A1", percent=50)])
    assert engine.calculate_total(cart) == 500.0


def test_invalid_percent_raises():
    with pytest.raises(ValueError):
        PercentDiscount(sku="A1", percent=150)


def test_total_never_negative():
    cart = [CartItem(product=BOOK, quantity=1)]
    engine = DiscountEngine([PercentDiscount(sku="A1", percent=100)])
    assert engine.calculate_total(cart) == 0.0
