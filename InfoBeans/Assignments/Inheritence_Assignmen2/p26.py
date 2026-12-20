# 26. Water Bill Calculator
# Problem Statement

# Water charges vary by usage type.

# Create:

# Residential
# Commercial
# Agricultural
from abc import ABC, abstractmethod

class WaterBill(ABC):

    def __init__(self, units):
        self.units = units

    @abstractmethod
    def calculate_bill(self):
        pass


class Residential(WaterBill):

    def calculate_bill(self):
        return self.units * 5


class Commercial(WaterBill):

    def calculate_bill(self):
        return self.units * 10


class Agricultural(WaterBill):

    def calculate_bill(self):
        return self.units * 2


# Creating objects

r1 = Residential(100)
c1 = Commercial(100)
a1 = Agricultural(100)

print("Residential Bill:", r1.calculate_bill())
print("Commercial Bill:", c1.calculate_bill())
print("Agricultural Bill:", a1.calculate_bill())