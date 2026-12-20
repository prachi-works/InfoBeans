class Product:
    def __init__(self, product_id, product_name, quantity, price):
        if quantity < 0 or price < 0:
            raise ValueError("Quantity and price cannot be negative")
        self.product_id = product_id
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Stock quantity must be positive")
        self.quantity += quantity

    def purchase(self, quantity):
        if quantity <= 0:
            raise ValueError("Purchase quantity must be positive")
        if quantity > self.quantity:
            print("Insufficient stock")
            return False
        self.quantity -= quantity
        return True

    def inventory_value(self):
        return self.quantity * self.price

    def display_product(self):
        print(self.product_name, "Quantity:", self.quantity,
              "Inventory value:", self.inventory_value())


if __name__ == "__main__":
    product = Product(1, "Notebook", 50, 40)
    product.purchase(10)
    product.add_stock(5)
    product.display_product()
