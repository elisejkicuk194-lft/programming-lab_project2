import pytest
from models import Product, DiscountedProduct, ShoppingList


@pytest.mark.parametrize('bought, status', [
    (False, '[ ]'),
    (True, '[V]')
])
def test_str(bought, status):
    product = Product('хлеб', 2, 50, 'еда', bought)

    assert str(product) == f'{status} хлеб — 2 шт., 50.00 руб./шт., еда'


@pytest.mark.parametrize('name, quantity, price', [
    ('хлеб', 2, 50),
    ('чай', 1, 120),
    ('пачка майонеза', 3, 100)
])
def test_add_remove_check(name, quantity, price):
    shopping = ShoppingList()

    shopping.add(Product(name, quantity, price))

    assert len(shopping.products) == 1
    assert shopping.total() == quantity * price

    # Повторное добавление обновляет товар
    shopping.add(Product(name, quantity + 1, price))

    assert len(shopping.products) == 1
    assert shopping.total() == (quantity + 1) * price

    assert shopping.check(name)
    assert shopping.total() == 0

    assert shopping.remove(name)
    assert shopping.products == ()


# Проверка полиморфизма
@pytest.mark.parametrize('product, expected', [
    (Product('чай', 1, 100), 100),
    (DiscountedProduct('чай', 1, 100, discount=20), 80),
    (DiscountedProduct('чай', 1, 100, discount=100), 0)
])
def test_price(product, expected):
    assert isinstance(product, Product)
    assert product.price == expected
    assert ShoppingList([product]).total() == expected


# Проверка инкапсуляции
def test_encapsulation():
    shopping = ShoppingList([Product('хлеб', 1, 50)])

    with pytest.raises(AttributeError):
        shopping.products = []

    with pytest.raises(AttributeError):
        shopping.products.append(Product('чай', 1, 100))

    assert len(shopping.products) == 1


@pytest.mark.parametrize('quantity, price', [
    (0, 50),
    (1, -3),
    (2, float('nan'))
])
def test_invalid_product(quantity, price):
    with pytest.raises(ValueError):
        Product('хлеб', quantity, price)


@pytest.mark.parametrize('category, expected', [
    ('еда', ['хлеб', 'чай']),
    ('дом', ['мыло']),
    ('одежда', [])
])
def test_generators(category, expected):
    shopping = ShoppingList([
        Product('хлеб', 2, 50, 'еда'),
        Product('чай', 1, 120, 'еда', True),
        Product('мыло', 3, 40, 'дом')
    ])

    assert shopping.item_names() == ['хлеб', 'чай', 'мыло']
    assert [p.name for p in shopping.unbought_items()] == ['хлеб', 'мыло']
    assert [p.name for p in shopping.category_items(category)] == expected
    assert shopping.total() == 220