# 24. Ride Sharing App Surge Pricing
# Problem Statement

# Surge pricing differs.

# Create:

# abstract class RidePricing

# Child:

# NormalTime
# PeakTime
# RainTime
from abc import ABC, abstractmethod

class RidePricing(ABC):

    def __init__(self, distance):
        self.distance = distance

    @abstractmethod
    def calculate_fare(self):
        pass


class NormalTime(RidePricing):

    def calculate_fare(self):
        return self.distance * 10


class PeakTime(RidePricing):

    def calculate_fare(self):
        return self.distance * 15


class RainTime(RidePricing):

    def calculate_fare(self):
        return self.distance * 20


# Creating objects

r1 = NormalTime(10)
r2 = PeakTime(10)
r3 = RainTime(10)

print("Normal Time Fare:", r1.calculate_fare())
print("Peak Time Fare:", r2.calculate_fare())
print("Rain Time Fare:", r3.calculate_fare())