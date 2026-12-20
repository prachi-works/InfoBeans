# Q18. Vehicle Insurance System
# Question: Create Vehicle, InsuredVehicle(Vehicle), and Car(InsuredVehicle). Calculate insurance amount.
class Vehicle:
    def __init__(self, brand, price):
        self._brand = brand
        self._price = price


class InsuredVehicle(Vehicle):
    def __init__(self, brand, price, rate):
        super().__init__(brand, price)
        self.__rate = rate

    def calculate_insurance(self):
        return self._price * self.__rate


class Car(InsuredVehicle):
    def __init__(self, brand, price, rate, number):
        super().__init__(brand, price, rate)
        self.__number = number

    def display(self):
        print("Brand:", self._brand)
        print("Car Number:", self.__number)
        print("Insurance:", self.calculate_insurance())


car = Car("Hyundai", 800000, 0.03, "MP04AB1234")
car.display()