
import pytest
from shopping_data import unbought_items, category_items, item_names
from main import total


# Общий набор товаров для тестирования
@pytest.fixture
def items():
    return [
        {
            'name': 'хлеб',
            'quantity': 2,
            'price': 50,
            'category': 'еда',
            'bought': False
        },
        {
            'name': 'чай',
            'quantity': 1,
            'price': 120,
            'category': 'еда',
            'bought': True
        },
        {
            'name': 'мыло',
            'quantity': 3,
            'price': 40,
            'category': 'дом',
            'bought': False
        }
    ]


# Проверяем список непокупленных товаров
@pytest.mark.parametrize('indices, expected', [
    ([0, 1, 2], [0, 2]),
    ([1], []),
    ([], [])
])
def test_unbought(items, indices, expected):
    result = unbought_items([items[i] for i in indices])

    assert result == [items[i] for i in expected]


# Проверяем выбор товаров по категории
@pytest.mark.parametrize('category, expected', [
    ('еда', [0, 1]),
    ('дом', [2]),
    ('одежда', [])
])
def test_category(items, category, expected):
    result = category_items(items, category)

    assert result == [items[i] for i in expected]


# Проверяем получение названий товаров
@pytest.mark.parametrize('indices, expected', [
    ([0, 1, 2], ['хлеб', 'чай', 'мыло']),
    ([1], ['чай']),
    ([], [])
])
def test_names(items, indices, expected):
    result = item_names([items[i] for i in indices])

    assert result == expected


# Проверяем сумму только непокупленных товаров
@pytest.mark.parametrize('indices, expected', [
    ([0, 1, 2], 220),
    ([1], 0),
    ([0], 100),
    ([], 0)
])
def test_total(items, indices, expected):
    result = total([items[i] for i in indices])

    assert result == expected
