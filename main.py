from product_manager import ProductManager
from product import Product

manager = ProductManager()

manager.add_product(Product("Laptop", 1250, 10))
manager.add_product(Product("Smartphone", 700, 20))
manager.add_product(Product("Monitor", 350, 50))
manager.add_product(Product("Tablet", 500, 40))
manager.add_product(Product("Keyboard", 80, 80))
manager.add_product(Product("Mouse", 40, 70))

print("Dostupni proizvodi: ")
manager.display_products()

print("Ukupna vrijednost proizvoda: ", manager.total_value())