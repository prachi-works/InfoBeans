# 21. Online Subscription Plans
# Problem Statement

# Streaming app has multiple subscription plans.

# Create:

# abstract class Subscription

# Child:

# BasicPlan
# StandardPlan
# PremiumPlan

# Each has different:

# price
# screen limits
from abc import ABC, abstractmethod

class Subscription(ABC):

    @abstractmethod
    def display_details(self):
        pass


class BasicPlan(Subscription):

    def __init__(self):
        self.price = 199
        self.screen_limit = 1

    def display_details(self):
        print("Basic Plan")
        print("Price:", self.price)
        print("Screen Limit:", self.screen_limit)


class StandardPlan(Subscription):

    def __init__(self):
        self.price = 399
        self.screen_limit = 2

    def display_details(self):
        print("Standard Plan")
        print("Price:", self.price)
        print("Screen Limit:", self.screen_limit)


class PremiumPlan(Subscription):

    def __init__(self):
        self.price = 599
        self.screen_limit = 4

    def display_details(self):
        print("Premium Plan")
        print("Price:", self.price)
        print("Screen Limit:", self.screen_limit)


# Creating objects

b1 = BasicPlan()
s1 = StandardPlan()
p1 = PremiumPlan()

b1.display_details()
print()

s1.display_details()
print()

p1.display_details()