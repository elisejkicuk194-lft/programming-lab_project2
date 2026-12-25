class Product:
    def __init__(self, name, quantity, price, category='прочее', bought=False):
        if not name.strip() or not category.strip():
            raise ValueError('Пустое название или категория')

        if quantity <= 0 or not 0 <= price < float('inf'):
            raise ValueError('Неверные цена или количество')

        self._name = name
        self._quantity = quantity
        self._price = price
        self._category = category
        self._bought = bought

    @property
    def name(self):
        return self._name

    @property
    def quantity(self):
        return self._quantity

    @property
    def price(self):
        return self._price

    @property
    def category(self):
        return self._category

    @property
    def bought(self):
        return self._bought

    def mark_bought(self):
        self._bought = True

    def __str__(self):
        status = '[V]' if self.bought else '[ ]'
        return (f'{status} {self.name} — {self.quantity} шт., '
                f'{self.price:.2f} руб./шт., {self.category}')

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return (self.name, self.quantity, self.price,
                self.category, self.bought) == (
                    other.name, other.quantity, other.price,
                    other.category, other.bought)

class DiscountedProduct(Product):
    def __init__(self, name, quantity, price, category='прочее',
                 bought=False, discount=0):
        super().__init__(name, quantity, price, category, bought)

        if not 0 <= discount <= 100:
            raise ValueError('Скидка должна быть от 0 до 100')

        self._discount = discount

    @property
    def price(self):
        return round(super().price * (1 - self._discount / 100), 2)


class ShoppingList:
    def __init__(self, products=None):
        self._products = list(products) if products is not None else []

    # Свойство только для чтения
    @property
    def products(self):
        return tuple(self._products)

    def add(self, product):
        for index, old_product in enumerate(self._products):
            if old_product.name == product.name:
                if old_product.bought:
                    product.mark_bought()

                self._products[index] = product
                return

        self._products.append(product)

    def remove(self, name, all_occurrences=False):
        for product in self._products:
            if product.name == name:
                if all_occurrences:
                    self._products = [
                        p for p in self._products if p.name != name
                    ]
                else:
                    self._products.remove(product)

                return True

        return False

    def check(self, name):
        for product in self._products:
            if product.name == name:
                product.mark_bought()
                return True

        return False

    def total(self):
        return sum(
            p.price * p.quantity
            for p in self._products if not p.bought
        )

    def list_products(self):
        return list(self._products)

    # Генераторы списков из ЛР 5
    def unbought_items(self):
        return [p for p in self._products if not p.bought]

    def category_items(self, category):
        return [p for p in self._products if p.category == category]

    def item_names(self):
        return [p.name for p in self._products]

    def expensive_items(self):
        return [p.name for p in self._products if p.price > 100]

    def upper_names(self):
        return [p.name.upper() for p in self._products]