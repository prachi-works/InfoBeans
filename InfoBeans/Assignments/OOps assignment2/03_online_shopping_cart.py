class ShoppingCart:
    total_carts = 0

    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.products = []
        self.total_bill = 0
        ShoppingCart.total_carts += 1

    def add_product(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.products.append({"name": name, "price": price})
        self.total_bill += price

    def remove_product(self, name):
        for product in self.products:
            if product["name"] == name:
                self.products.remove(product)
                self.total_bill -= product["price"]
                return True
        return False

    @staticmethod
    def apply_discount(amount, discount_percentage):
        if not 0 <= discount_percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")
        return amount - (amount * discount_percentage / 100)

    def final_amount(self, discount_percentage=0):
        return self.apply_discount(self.total_bill, discount_percentage)

    def display_cart(self):
        print("Customer:", self.customer_name)
        for product in self.products:
            print(product["name"], "-", product["price"])
        print("Total:", self.total_bill)


if __name__ == "__main__":
    cart = ShoppingCart("Rahul")
    cart.add_product("Keyboard", 1200)
    cart.add_product("Mouse", 500)
    cart.display_cart()
    print("After 10% discount:", cart.final_amount(10))
    print("Total carts:", ShoppingCart.total_carts)
