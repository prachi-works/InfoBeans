from abc import ABC, abstractmethod

class FoodItem(ABC):

    @abstractmethod
    def calculate_gst(self, price):
        pass


class VegFood(FoodItem):

    def calculate_gst(self, price):
        return price * 0.05


class NonVegFood(FoodItem):

    def calculate_gst(self, price):
        return price * 0.12


class Beverage(FoodItem):

    def calculate_gst(self, price):
        return price * 0.18


price = float(input("Enter food price: "))

if price <= 0:
    print("Invalid Price")

else:
    food_items = [VegFood(), NonVegFood(), Beverage()]

    names = ["Veg Food", "Non-Veg Food", "Beverage"]

    for name, item in zip(names, food_items):

        gst = item.calculate_gst(price)
        final_bill = price + gst

        print("\n", name)
        print("Food Price =", price)
        print("GST =", gst)
        print("Final Bill =", final_bill)