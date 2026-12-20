class Order:
    SERVICE_TAX_RATE = 5

    def __init__(self, table_number):
        self.table_number = table_number
        self.ordered_items = []

    def add_item(self, item_name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.ordered_items.append({"name": item_name, "price": price})

    def remove_item(self, item_name):
        for item in self.ordered_items:
            if item["name"] == item_name:
                self.ordered_items.remove(item)
                return True
        return False

    def calculate_total(self):
        total = 0
        for item in self.ordered_items:
            total += item["price"]
        return total

    @staticmethod
    def calculate_service_tax(amount, tax_rate):
        return amount * tax_rate / 100

    def display_bill(self):
        subtotal = self.calculate_total()
        tax = self.calculate_service_tax(subtotal, self.SERVICE_TAX_RATE)
        print("Table:", self.table_number)
        for item in self.ordered_items:
            print(item["name"], item["price"])
        print("Subtotal:", subtotal)
        print("Service tax:", tax)
        print("Final bill:", subtotal + tax)


if __name__ == "__main__":
    order = Order(5)
    order.add_item("Pizza", 250)
    order.add_item("Juice", 80)
    order.display_bill()
