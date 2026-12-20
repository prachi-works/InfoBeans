# 29. Insurance Premium Calculator
# Problem Statement

# Insurance premium varies.

# Create:

# HealthInsurance
# CarInsurance
# LifeInsurance
from abc import ABC, abstractmethod

class Insurance(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def calculate_premium(self):
        pass


class HealthInsurance(Insurance):

    def calculate_premium(self):
        return self.amount * 0.05


class CarInsurance(Insurance):

    def calculate_premium(self):
        return self.amount * 0.03


class LifeInsurance(Insurance):

    def calculate_premium(self):
        return self.amount * 0.02


# Creating objects

h1 = HealthInsurance(100000)
c1 = CarInsurance(100000)
l1 = LifeInsurance(100000)

print("Health Insurance Premium:", h1.calculate_premium())
print("Car Insurance Premium:", c1.calculate_premium())
print("Life Insurance Premium:", l1.calculate_premium())