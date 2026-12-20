# 20. Ticket Booking System
# Problem Statement

# Ticket prices differ by seat category.

# Create:

# abstract class Ticket

# Child:

# SilverTicket
# GoldTicket
# PlatinumTicket
from abc import ABC, abstractmethod

class Ticket(ABC):

    def __init__(self, customer_name, quantity):
        self.customer_name = customer_name
        self.quantity = quantity

    @abstractmethod
    def calculate_price(self):
        pass


class SilverTicket(Ticket):

    def calculate_price(self):
        return self.quantity * 200


class GoldTicket(Ticket):

    def calculate_price(self):
        return self.quantity * 400


class PlatinumTicket(Ticket):

    def calculate_price(self):
        return self.quantity * 600


# Creating objects

t1 = SilverTicket("Rahul", 2)
t2 = GoldTicket("Amit", 2)
t3 = PlatinumTicket("Priya", 2)

print("Silver Ticket Price:", t1.calculate_price())
print("Gold Ticket Price:", t2.calculate_price())
print("Platinum Ticket Price:", t3.calculate_price())