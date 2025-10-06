from product import Product

class ProductManager(Product):
    def __init__(self):
        self.products = []
        
    def add_product(self, product):
        self.products.append(product)
        
    def display_products(self):
        for product in self.products:
            product.display_info()
            
    def total_value(self):
        return sum(product.price * product.quantity for product in self.products)
		
	def remove_product_by_name(self, name):
        self.products = [product for product in self.products if product != name]
