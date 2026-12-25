from models import Product, DiscountedProduct, ShoppingList

shopping = ShoppingList()

shopping.add(Product('хлеб', 2, 50, 'еда'))
shopping.add(DiscountedProduct('чай', 1, 200, 'еда', discount=25))

for product in shopping.products:
    print(product)

print(shopping.total())

shopping.check('хлеб')

print(shopping.total())