# -# Discount Engine

Движок расчёта скидок для корзины товаров.

## Структура проекта

```
discount_engine/
├── README.md
├── discount_engine/
│   ├── __init__.py
│   ├── models.py
│   ├── discounts.py
│   └── engine.py
└── tests/
    └── test_engine.py
```

## Установка

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install pytest
```

## Запуск тестов

```bash
pytest tests/
```

## Использование

```python
from discount_engine.models import Product, CartItem
from discount_engine.discounts import PercentDiscount
from discount_engine.engine import DiscountEngine

product = Product(sku="A1", name="Книга", price=1000.0)
cart = [CartItem(product=product, quantity=3)]

engine = DiscountEngine([PercentDiscount(sku="A1", percent=10)])
total = engine.calculate_total(cart)
print(total)  # 2700.0
```
