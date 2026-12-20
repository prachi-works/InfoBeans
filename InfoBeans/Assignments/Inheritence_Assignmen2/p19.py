# 19. Courier Service Pricing
# Problem Statement

# Pricing depends on package type.

# Create:

# abstract class Courier

# Child:

# NormalCourier
# ExpressCourier
# SameDayCourier

from abc import ABC, abstractmethod

class Courier(ABC):

    def __init__(self, weight):
        self.weight = weight

    @abstractmethod
    def calculate_price(self):
        pass


class NormalCourier(Courier):

    def calculate_price(self):
        return self.weight * 50


class ExpressCourier(Courier):

    def calculate_price(self):
        return self.weight * 100


class SameDayCourier(Courier):

    def calculate_price(self):
        return self.weight * 150


# Creating objects

c1 = NormalCourier(2)
c2 = ExpressCourier(2)
c3 = SameDayCourier(2)

print("Normal Courier Price:", c1.calculate_price())
print("Express Courier Price:", c2.calculate_price())
print("Same Day Courier Price:", c3.calculate_price())