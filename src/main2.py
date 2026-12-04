import random
import shopping_data

# Фиксируем seed для воспроизводимости случайных событий (требование ЛР)
random.seed(42)


def show_help():
    """Выводит справку по командам."""
    print("Команды:")
    print("  help                          — справка")
    print("  add <товар>                   — добавить товар")
    print("  remove <товар> [all]          — удалить товар (если указать 'all', удалятся все вхождения)")
    print("  list                          — показать список")
    print("  tip                           — случайный совет по покупкам")
    print("  clear                         — очистить список")
    print("  exit                          — выход")


def add_item(items, name):
    """Добавляет товар в строку, если его там еще нет."""
    # Проверка на дубликат (ищем ';товар;' чтобы избежать совпадений с частью слова)
    if (";" + items).find(";" + name + ";") != -1:
        print(f"Товар '{name}' уже есть в списке.")
        return items

    # Добавляем товар и разделитель
    items += name + ";"
    print(f"Товар '{name}' добавлен.")
    return items


def remove_item(items, name, all_occurrences=False):
    """
    Удаляет товар из строки.
    all_occurrences: если False, удаляется только первое вхождение (по умолчанию),
                     если True — все вхождения.
    """
    target = name + ";"

    # Проверяем, есть ли вообще такой товар
    if items.find(target) == -1:
        print(f"Товар '{name}' не найден.")
        return items

    # Используем аргумент по умолчанию для определения количества замен
    count = -1 if all_occurrences else 1

    items = items.replace(target, "", count)
    print(f"Товар '{name}' удален.")
    return items


def list_items(items):
    """Выводит список покупок."""
    if items == "":
        print("Список пуст.")
    else:
        # Заменяем ';' на ', ' для красивого вывода и убираем последнюю запятую
        formatted_items = items.replace(";", ", ").rstrip(", ")
        print("Ваш список: " + formatted_items)


def random_tip():
    """Выводит случайный совет без использования списков (через find и срезы)."""
    tips_str = shopping_data.TIPS
    # Считаем количество советов (количество ; + 1)
    num_tips = tips_str.count(";") + 1
    rand_idx = random.randint(0, num_tips - 1)

    # Ищем нужный совет с помощью цикла и find
    current_idx = 0
    start = 0
    while True:
        end = tips_str.find(";", start)
        if end == -1:
            end = len(tips_str)

        if current_idx == rand_idx:
            print("💡 Совет: " + tips_str[start:end])
            break

        start = end + 1
        current_idx += 1


def main():
    print("=== Список покупок ===")
    print("Доступные категории: " + shopping_data.CATEGORIES.replace(";", ", "))
    print("Введите 'help' для списка команд.")

    # Единственная переменная для хранения списка (строка)
    items = ""

    while True:
        raw = input("> ").strip()
        if raw == "":
            continue

        # Разбор команды без split() (так как split возвращает список)
        space = raw.find(" ")
        if space == -1:
            command = raw.lower()
            args = ""
        else:
            command = raw[:space].lower()
            args = raw[space + 1:].strip()

        if command == "help":
            show_help()

        elif command == "list":
            list_items(items)

        elif command == "add":
            if args == "":
                print("Формат: add <товар>")
                continue
            items = add_item(items, args)

        elif command == "remove":
            if args == "":
                print("Формат: remove <товар> [all]")
                continue

            # Проверяем, просит ли пользователь удалить все вхождения (аргумент all)
            all_occ = False
            name = args
            if args.endswith(" all"):
                all_occ = True
                name = args[:-4].strip()  # Отрезаем " all"

            items = remove_item(items, name, all_occ)

        elif command == "tip":
            random_tip()

        elif command == "clear":
            items = ""
            print("Список очищен.")

        elif command == "exit":
            print("До свидания!")
            break

        else:
            print("Неизвестная команда. Введите 'help'.")


if __name__ == "__main__":
    main()