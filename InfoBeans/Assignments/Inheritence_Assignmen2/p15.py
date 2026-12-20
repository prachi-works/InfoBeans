# 15. Payment Processing System
# Problem Statement

# Payment methods process payments differently.

# Create:

# abstract class Payment

# Child:

# CreditCard
# DebitCard
# UPI
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCard(Payment):

    def process_payment(self, amount):
        print(f"Payment of Rs.{amount} processed through Credit Card.")


class DebitCard(Payment):

    def process_payment(self, amount):
        print(f"Payment of Rs.{amount} processed through Debit Card.")


class UPI(Payment):

    def process_payment(self, amount):
        print(f"Payment of Rs.{amount} processed through UPI.")


# Runtime Polymorphism

payments = [CreditCard(), DebitCard(), UPI()]

amount = float(input("Enter payment amount: "))

if amount > 0:

    for payment in payments:
        payment.process_payment(amount)

else:
    print("Invalid amount. Please enter an amount greater than zero.")