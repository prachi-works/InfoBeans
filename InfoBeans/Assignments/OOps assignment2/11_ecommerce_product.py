class Product:
    GST_RATE = 18

    def __init__(self, product_name, price, category):
        self.product_name = product_name
        self.price = price
        self.category = category

    @staticmethod
    def calculate_gst(price, gst_rate):
        return price * gst_rate / 100

    def category_discount(self):
        if self.category.lower() == "electronics":
            return 5
        elif self.category.lower() == "clothing":
            return 10
        return 0

    def final_price(self):
        discount = self.price * self.category_discount() / 100
        discounted_price = self.price - discount
        gst = self.calculate_gst(discounted_price, Product.GST_RATE)
        return discounted_price + gst

    def display(self):
        print("Product:", self.product_name)
        print("Final price including GST:", round(self.final_price(), 2))


if __name__ == "__main__":
    product = Product("Headphones", 2000, "Electronics")
    product.display()
