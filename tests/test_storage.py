import pytest
from test_storage import load_shopping, save_shopping


# Проверяем сохранение разных наборов товаров
@pytest.mark.parametrize('items', [
    [],
    [
        {
            'name': 'хлеб',
            'quantity': 2,
            'price': 50.0,
            'category': 'еда',
            'bought': False
        }
    ],
    [
        {
            'name': 'чай',
            'quantity': 1,
            'price': 120.5,
            'category': 'еда',
            'bought': True
        },
        {
            'name': 'мыло',
            'quantity': 3,
            'price': 40.0,
            'category': 'дом',
            'bought': False
        }
    ]
])
def test_save_load(tmp_path, items):
    # Создаём путь к временному файлу
    filename = tmp_path / 'shopping.csv'

    save_shopping(filename, items)

    # Сравниваем загруженные данные с исходными
    assert load_shopping(filename) == items


# Проверяем различные ошибки в CSV
@pytest.mark.parametrize('content', [
    'wrong,header\n',
    'name,quantity,price,category,bought\nхлеб,abc,50,еда,False\n',
    'name,quantity,price,category,bought\nхлеб,2,50,еда,unknown\n',
    'name,quantity,price,category,bought\nхлеб,2\n'
])
def test_invalid_csv(tmp_path, content):
    filename = tmp_path / 'shopping.csv'

    # Записываем некорректные данные
    filename.write_text(content, encoding='utf-8')

    # Ожидаем исключение ValueError
    with pytest.raises(ValueError):
        load_shopping(filename)


def test_missing_file(tmp_path):
    # Проверяем загрузку несуществующего файла
    with pytest.raises(FileNotFoundError):
        load_shopping(tmp_path / 'missing.csv')
