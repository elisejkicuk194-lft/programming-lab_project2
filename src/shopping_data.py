# Категории товаров (строка, разделенная ;)
CATEGORIES = "Фрукты;Овощи;Молочные продукты;Мясо;Бакалея;Напитки;Бытовая химия"

TIPS = [
    "Не ходите в магазин голодным",
    "Пишите список заранее",
    "Проверяйте сроки годности",
    "Сравнивайте цены на верхних и нижних полках"
]
def unbought_items(items):
    # Возвращает список некупленных товаров.
    return [item for item in items if not item['bought']]


def category_items(items, category):
    # Возвращает товары заданной категории.
    matches = [
        item if item['category'] == category else None
        for item in items
    ]

    # Убираем неподходящие товары
    return [item for item in matches if item is not None]


def item_names(items):
    # Возвращает список названий товаров.
    return [item['name'] for item in items]