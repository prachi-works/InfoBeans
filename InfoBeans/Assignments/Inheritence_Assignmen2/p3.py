from abc import ABC, abstractmethod

class ElectricityBill(ABC):

    @abstractmethod
    def calculate_bill(self, units):
        pass


class Residential(ElectricityBill):

    def calculate_bill(self, units):
        return units * 5


class Commercial(ElectricityBill):

    def calculate_bill(self, units):
        return units * 8


class Industrial(ElectricityBill):

    def calculate_bill(self, units):
        return units * 12


units = int(input("Enter electricity units: "))

r = Residential()
c = Commercial()
i = Industrial()

print("Residential Bill =", r.calculate_bill(units))
print("Commercial Bill =", c.calculate_bill(units))
print("Industrial Bill =", i.calculate_bill(units))