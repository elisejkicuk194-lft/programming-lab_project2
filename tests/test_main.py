from main import add_item, remove_item, mark_bought, total


def test_add_update_remove():
    items = []

    # Добавляем товар
    add_item(items, 'хлеб', '50')

    # Обновляем цену и количество
    add_item(items, 'хлеб', '60', '2', 'еда')

    # Проверяем отсутствие дубликатов
    assert len(items) == 1
    assert total(items) == 120

    # Отмечаем товар как купленный
    mark_bought(items, 'хлеб')
    assert total(items) == 0

    # Удаляем товар
    remove_item(items, 'хлеб')
    assert items == []


def test_invalid_add():
    items = []

    # Проверяем добавление с неправильной ценой
    add_item(items, 'хлеб', 'abc')

    assert items == []