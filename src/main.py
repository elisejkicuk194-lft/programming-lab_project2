import random
import shopping_data

random.seed(42)


def show_help():
    print("Команды:")
    print("  help                          — справка")
    print("  add <товар> <цена>            — добавить товар с ценой")
    print("  remove <товар> [all]          — удалить товар")
    print("  list                          — показать список")
    print("  buy <товар>                   — отметить как купленное")
    print("  total                         — подсчитать сумму")
    print("  expensive                     — показать товары дороже 100 руб.")
    print("  upper                         — вывести список заглавными буквами")
    print("  tip                           — случайный совет")
    print("  exit                          — выход")


def add_item(items, prices, name, price_str):
    """Добавляет товар в список и его цену в словарь."""
    try:
        price = float(price_str)
    except ValueError:
        print("Ошибка: цена должна быть числом (например, 50 или 49.99).")
        return

    if name in items:
        print(f"Товар '{name}' уже есть в списке. Цена обновлена.")
    else:
        items.append(name)
        print(f"Товар '{name}' добавлен.")

    prices[name] = price


def remove_item(items, prices, name, all_occurrences=False):
    """Удаляет товар из списка и его цену из словаря."""
    if name not in items:
        print(f"Товар '{name}' не найден.")
        return

    if all_occurrences:
        items[:] = [i for i in items if i != name]
    else:
        items.remove(name)

    if name in prices:
        del prices[name]

    print(f"Товар '{name}' удален.")


def total(items, prices):
    """Считает итоговую сумму на основе введенных цен."""
    return sum(prices.get(item, 0) for item in items)


def mark_bought(bought, name):
    """Отмечает товар как купленный (добавляет во множество)."""
    bought.add(name)
    print(f"Товар '{name}' отмечен как купленный.")


def list_items(items, bought, prices):
    """Выводит список с отметками о покупке и ценами."""
    if not items:
        print("Список пуст.")
        return

    for item in items:
        status = "[V]" if item in bought else "[ ]"
        price = prices.get(item, 0)
        print(f"{status} {item} — {price} руб.")


def show_expensive(items, prices):
    """Выводит товары дороже 100 рублей."""
    expensive_items = [i for i in items if prices.get(i, 0) > 100]

    if expensive_items:
        print("Дорогие товары (>100 руб.): " + ", ".join(expensive_items))
    else:
        print("Дорогих товаров в списке нет.")


def show_upper(items):
    """Выводит список заглавными буквами."""
    upper_items = [i.upper() for i in items]
    print("Список заглавными буквами: " + ", ".join(upper_items))


def main():
    print("=== Список покупок (ЛР 4) ===")
    print("Введите 'help' для списка команд.")

    items = []
    bought = set()
    prices = {}

    while True:
        raw = input("> ").strip()
        if raw == "":
            continue

        parts = raw.split()
        command = parts[0].lower()

        if command == "help":
            show_help()

        elif command == "list":
            list_items(items, bought, prices)

        elif command == "add":
            if len(parts) >= 3:
                # Передаем имя и цену в виде строки
                add_item(items, prices, parts[1], parts[2])
            else:
                print("Формат: add <товар> <цена>")

        elif command == "remove":
            if len(parts) > 1:
                all_occ = len(parts) > 2 and parts[2].lower() == "all"
                remove_item(items, prices, parts[1], all_occ)
            else:
                print("Формат: remove <товар> [all]")

        elif command == "buy":
            if len(parts) > 1:
                if parts[1] in items:
                    mark_bought(bought, parts[1])
                else:
                    print("Сначала добавьте товар в список.")
            else:
                print("Формат: buy <товар>")

        elif command == "total":
            print(f"Итоговая сумма: {total(items, prices)} руб.")

        elif command == "expensive":
            show_expensive(items, prices)

        elif command == "upper":
            show_upper(items)

        elif command == "tip":
            print("💡 Совет: " + random.choice(shopping_data.TIPS))

        elif command == "exit":
            print("До свидания!")
            break
        else:
            print("Неизвестная команда. Введите 'help'.")


if __name__ == "__main__":
    main()