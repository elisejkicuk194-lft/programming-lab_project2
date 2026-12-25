import pytest
from app import App
from storage import Storage


@pytest.mark.parametrize('command, name, price', [
    ('add пачка майонеза 120', 'пачка майонеза', 120),
    ('add зарядка для телефона 850', 'зарядка для телефона', 850),
    ('add "кабель 2 метра" 300', 'кабель 2 метра', 300),
    ('add_discount банка кофе 200 25', 'банка кофе', 150)
])
def test_add_product(tmp_path, monkeypatch, command, name, price):
    storage = Storage(tmp_path / 'shopping.csv')
    commands = iter([command, 'exit'])

    monkeypatch.setattr('builtins.input', lambda _: next(commands))

    App(storage).run()

    product = storage.load()[0]

    assert product.name == name
    assert product.price == price