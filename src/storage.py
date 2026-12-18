import csv

# Названия колонок CSV-файла
FIELDS = ['name', 'quantity', 'price', 'category', 'bought']


def load_shopping(filename):
    """Загружает список покупок из CSV."""
    items = []

    with open(filename, encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file, strict=True)

        # Проверяем названия колонок
        if reader.fieldnames != FIELDS:
            raise ValueError('Некорректные колонки CSV')

        try:
            for row in reader:
                # Проверяем наличие всех значений
                if None in row or any(value is None for value in row.values()):
                    raise ValueError('Некорректная строка CSV')

                quantity = int(row['quantity'])
                price = float(row['price'])

                # Проверяем корректность данных
                if quantity <= 0 or not 0 <= price < float('inf'):
                    raise ValueError('Некорректное количество или цена')

                if row['bought'] not in ('True', 'False'):
                    raise ValueError('Некорректный статус покупки')

                if not row['name'] or not row['category']:
                    raise ValueError('Пустое название или категория')

                # Добавляем товар в список
                items.append({
                    'name': row['name'],
                    'quantity': quantity,
                    'price': price,
                    'category': row['category'],
                    'bought': row['bought'] == 'True'
                })

        except csv.Error as error:
            raise ValueError('Некорректный CSV') from error

    return items


def save_shopping(filename, items):
    # сохраняем список покупок в csv
    with open(filename, 'w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        # Записываем заголовки и товары
        writer.writeheader()
        writer.writerows(items)