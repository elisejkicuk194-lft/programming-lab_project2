
import random
from pathlib import Path
import shopping_data
from storage import load_shopping, save_shopping

random.seed(42)

# Путь к CSV-файлу в корневой папке проекта
FILE = Path(__file__).resolve().parent.parent / 'shopping.csv'


def show_help():
    print('Команды:')
    print('  help — справка')
    print('  add <товар> <цена> [количество] [категория] — добавить товар')
    print('  remove <товар> [all] — удалить товар')
    print('  list — показать список')
    print('  buy <товар> — отметить как купленное')
    print('  total — сумма непокупленных товаров')
    print('  expensive — товары дороже 100 руб.')
    print('  upper — список заглавными буквами')
    print('  unbought — непокупленные товары')
    print('  category <категория> — товары категории')
    print('  names — названия товаров')
    print('  tip — случайный совет')
    print('  exit — выход')


def add_item(items, name, price_str, quantity_str='1', category='прочее'):
    """Добавляет товар или обновляет его данные."""

    # Проверяем цену и количество
    try:
        price = float(price_str)
        quantity = int(quantity_str)

        if not 0 <= price < float('inf') or quantity <= 0:
            raise ValueError

    except ValueError:
        print('Ошибка: проверьте цену и количество.')
        return

    # Если товар уже существует, обновляем его
    for item in items:
        if item['name'] == name:
            item['price'] = price
            item['quantity'] = quantity
            item['category'] = category

            print(f"Товар '{name}' уже есть в списке. Данные обновлены.")
            return

    # Добавляем новый товар в виде словаря
    items.append({
        'name': name,
        'quantity': quantity,
        'price': price,
        'category': category,
        'bought': False
    })

    print(f"Товар '{name}' добавлен.")


def remove_item(items, name, all_occurrences=False):
    """Удаляет товар из списка."""

    for item in items:
        if item['name'] == name:

            # Удаляем все совпадения или один товар
            if all_occurrences:
                items[:] = [i for i in items if i['name'] != name]
            else:
                items.remove(item)

            print(f"Товар '{name}' удален.")
            return

    print(f"Товар '{name}' не найден.")


def total(items):
    """Считает стоимость непокупленных товаров."""

    # Учитываем цену и количество товара
    return sum(
        item['price'] * item['quantity']
        for item in items
        if not item['bought']
    )


def mark_bought(items, name):
    """Отмечает товар как купленный."""

    for item in items:
        if item['name'] == name:
            item['bought'] = True
            print(f"Товар '{name}' отмечен как купленный.")
            return

    print('Сначала добавьте товар в список.')


def list_items(items):
    """Выводит список товаров и информацию о них."""

    if not items:
        print('Список пуст.')
        return

    for item in items:
        # Определяем отметку о покупке
        status = '[V]' if item['bought'] else '[ ]'

        print(
            f"{status} {item['name']} — "
            f"{item['quantity']} шт., "
            f"{item['price']} руб./шт., "
            f"{item['category']}"
        )


def show_expensive(items):
    """Выводит товары дороже 100 рублей."""

    expensive_items = [
        i['name'] for i in items if i['price'] > 100
    ]

    if expensive_items:
        print('Дорогие товары (>100 руб.): ' + ', '.join(expensive_items))
    else:
        print('Дорогих товаров в списке нет.')


def show_upper(items):
    """Выводит названия товаров заглавными буквами."""

    upper_items = [i['name'].upper() for i in items]

    print('Список заглавными буквами: ' + ', '.join(upper_items))


def main():
    print('=== Список покупок (ЛР 5) ===')
    print("Введите 'help' для списка команд.")

    # Загружаем список покупок из файла
    try:
        items = load_shopping(FILE)

    except FileNotFoundError:
        # Если файла нет, создаём пустой список
        items = []
        save_shopping(FILE, items)

    except (ValueError, OSError) as error:
        print(f'Ошибка загрузки: {error}')
        return

    # Основной цикл программы
    while True:
        raw = input('> ').strip()

        if raw == '':
            continue

        parts = raw.split()
        command = parts[0].lower()

        if command == 'help':
            show_help()

        elif command == 'list':
            list_items(items)

        elif command == 'add':
            if 3 <= len(parts) <= 5:
                add_item(items, *parts[1:])

                # Сохраняем изменения в файл
                save_shopping(FILE, items)
            else:
                print('Формат: add <товар> <цена> [количество] [категория]')

        elif command == 'remove':
            if len(parts) > 1:
                all_occ = len(parts) > 2 and parts[2].lower() == 'all'
                remove_item(items, parts[1], all_occ)

                # Сохраняем список после удаления
                save_shopping(FILE, items)
            else:
                print('Формат: remove <товар> [all]')

        elif command == 'buy':
            if len(parts) > 1:
                mark_bought(items, parts[1])

                # Сохраняем статус покупки
                save_shopping(FILE, items)
            else:
                print('Формат: buy <товар>')

        elif command == 'total':
            print(f'Осталось потратить: {total(items):.2f} руб.')

        elif command == 'expensive':
            show_expensive(items)

        elif command == 'upper':
            show_upper(items)

        # Новые команды для генераторов списков
        elif command == 'unbought':
            list_items(shopping_data.unbought_items(items))

        elif command == 'category':
            if len(parts) > 1:
                list_items(shopping_data.category_items(items, parts[1]))
            else:
                print('Формат: category <категория>')

        elif command == 'names':
            print(', '.join(shopping_data.item_names(items)))

        elif command == 'tip':
            print('💡 Совет: ' + random.choice(shopping_data.TIPS))

        elif command == 'exit':
            print('До свидания!')
            break

        else:
            print("Неизвестная команда. Введите 'help'.")


if __name__ == '__main__':
    main()
