import pytest
from models import Product, DiscountedProduct
from storage import Storage


@pytest.mark.parametrize('products', [
    [],
    [Product('хлеб', 2, 50, 'еда')],
    [
        Product('чай', 1, 120.5, 'еда', True),
        Product('мыло', 3, 40, 'дом')
    ],
    [DiscountedProduct('чай', 2, 100, 'еда', discount=20)]
])
def test_save_load(tmp_path, products):
    storage = Storage(tmp_path / 'shopping.csv')

    storage.save(products)

    assert storage.load() == products


# Проверка повреждённого CSV
@pytest.mark.parametrize('content', [
    'wrong,header\n',
    'name,quantity,price,category,bought\nхлеб,abc,50,еда,False\n',
    'name,quantity,price,category,bought\nхлеб,2,50,еда,unknown\n',
    'name,quantity,price,category,bought\nхлеб,2\n'
])
def test_invalid_csv(tmp_path, content):
    filename = tmp_path / 'shopping.csv'
    filename.write_text(content, encoding='utf-8')

    with pytest.raises(ValueError):
        Storage(filename).load()


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        Storage(tmp_path / 'missing.csv').load()