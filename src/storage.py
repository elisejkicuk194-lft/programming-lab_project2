import csv
from models import Product


class Storage:
    FIELDS = ['name', 'quantity', 'price', 'category', 'bought']

    def __init__(self, filename):
        self._filename = filename

    # Загрузка товаров
    def load(self):
        products = []

        with open(self._filename, encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file, strict=True)

            try:
                if reader.fieldnames != self.FIELDS:
                    raise ValueError('Некорректные колонки CSV')

                for row in reader:
                    if None in row or any(v is None for v in row.values()):
                        raise ValueError('Некорректная строка CSV')

                    if row['bought'] not in ('True', 'False'):
                        raise ValueError('Некорректное состояние товара')

                    products.append(Product(
                        row['name'],
                        int(row['quantity']),
                        float(row['price']),
                        row['category'],
                        row['bought'] == 'True'
                    ))

            except csv.Error as error:
                raise ValueError('Некорректный CSV') from error

        return products

    # Сохранение товаров
    def save(self, products):
        with open(self._filename, 'w', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDS)
            writer.writeheader()

            for product in products:
                writer.writerow({
                    'name': product.name,
                    'quantity': product.quantity,
                    'price': product.price,
                    'category': product.category,
                    'bought': product.bought
                })