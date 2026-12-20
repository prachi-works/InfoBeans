
# 28. Transport Ticket Pricing
# Problem Statement

# Transport fares differ.

# Create:

# Bus
# Train
# Flight
from abc import ABC, abstractmethod

class Transport(ABC):

    def __init__(self, distance):
        self.distance = distance

    @abstractmethod
    def calculate_fare(self):
        pass


class Bus(Transport):

    def calculate_fare(self):
        return self.distance * 5


class Train(Transport):

    def calculate_fare(self):
        return self.distance * 3


class Flight(Transport):

    def calculate_fare(self):
        return self.distance * 10



b1 = Bus(100)
t1 = Train(100)
f1 = Flight(100)

print("Bus Fare:", b1.calculate_fare())
print("Train Fare:", t1.calculate_fare())
print("Flight Fare:", f1.calculate_fare())