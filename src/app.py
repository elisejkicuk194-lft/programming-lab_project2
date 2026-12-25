import random
import shlex
from models import Product, DiscountedProduct, ShoppingList
from shopping_data import TIPS


class App:
    def __init__(self, storage):
        self._storage = storage
        self._shopping = ShoppingList()

    def show_help(self):
        print('Команды:')
        print('add название цена [количество] [категория]')
        print('add_discount название цена скидка [количество] [категория]')
        print('remove название [all]')
        print('buy название')
        print('list, total, expensive, upper, unbought, names')
        print('category категория')
        print('tip, help, exit')

    def show_products(self, products):
        if not products:
            print('Список пуст.')

        for product in products:
            print(product)

    def add_product(self, args, discounted=False):
        # Ищем позицию цены
        price_index = None

        for index in range(1, len(args)):
            try:
                float(args[index])
                price_index = index
                break
            except ValueError:
                continue

        if price_index is None:
            raise ValueError('Укажите название и цену товара')

        name = ' '.join(args[:price_index])
        price = float(args[price_index])
        next_index = price_index + 1

        # Считываем скидку
        discount = 0

        if discounted:
            if len(args) <= next_index:
                raise ValueError('Укажите скидку')

            discount = float(args[next_index])
            next_index += 1

        quantity = int(args[next_index]) if len(args) > next_index else 1
        category = ' '.join(args[next_index + 1:]) or 'прочее'

        if discounted:
            product = DiscountedProduct(
                name, quantity, price, category, discount=discount
            )
        else:
            product = Product(name, quantity, price, category)

        self._shopping.add(product)
        self._storage.save(self._shopping.products)

        print(f'Товар {name} добавлен или обновлён.')

    def run(self):
        print('=== Список покупок ===')
        print("Введите 'help' для списка команд.")

        # Загружаем сохранённые товары
        try:
            self._shopping = ShoppingList(self._storage.load())

        except FileNotFoundError:
            try:
                self._storage.save([])
            except OSError as error:
                print(f'Ошибка сохранения: {error}')
                return

        except (ValueError, OSError) as error:
            print(f'Ошибка загрузки: {error}')
            return

        while True:
            try:
                parts = shlex.split(input('> '))

                if not parts:
                    continue

                command = parts[0].lower()
                args = parts[1:]

                if command == 'help':
                    self.show_help()

                elif command == 'add':
                    self.add_product(args)

                elif command == 'add_discount':
                    self.add_product(args, True)

                elif command == 'list':
                    self.show_products(self._shopping.list_products())

                elif command == 'remove':
                    all_occurrences = (
                        len(args) > 1 and args[-1].lower() == 'all'
                    )

                    name = ' '.join(
                        args[:-1] if all_occurrences else args
                    )

                    if not name:
                        raise ValueError('Укажите название товара')

                    if self._shopping.remove(name, all_occurrences):
                        self._storage.save(self._shopping.products)
                        print('Товар удалён.')
                    else:
                        print('Товар не найден.')

                elif command == 'buy':
                    if not args:
                        raise ValueError('Укажите название товара')

                    if self._shopping.check(' '.join(args)):
                        self._storage.save(self._shopping.products)
                        print('Товар куплен.')
                    else:
                        print('Товар не найден.')

                elif command == 'total':
                    print(f'Осталось потратить: {self._shopping.total():.2f} руб.')

                elif command == 'expensive':
                    print(', '.join(self._shopping.expensive_items()))

                elif command == 'upper':
                    print(', '.join(self._shopping.upper_names()))

                elif command == 'unbought':
                    self.show_products(self._shopping.unbought_items())

                elif command == 'category':
                    if not args:
                        raise ValueError('Укажите категорию')

                    self.show_products(
                        self._shopping.category_items(' '.join(args))
                    )

                elif command == 'names':
                    print(', '.join(self._shopping.item_names()))

                elif command == 'tip':
                    print(random.choice(TIPS))

                elif command == 'exit':
                    print('До свидания!')
                    break

                else:
                    print("Неизвестная команда. Введите 'help'.")

            except (EOFError, KeyboardInterrupt):
                print('До свидания!')
                break

            except (ValueError, OSError) as error:
                print(f'Ошибка: {error}')