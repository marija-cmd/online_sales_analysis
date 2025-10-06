from product_manager import ProductManager
from product import Product

manager = ProductManager()

manager.add_product(Product("Laptop", 1250, 13))
manager.add_product(Product("Smartphone", 700, 23))
manager.add_product(Product("Monitor", 350, 53))
manager.add_product(Product("Tablet", 500, 43))
manager.add_product(Product("Keyboard", 80, 83))
manager.add_product(Product("Mouse", 40, 73))

