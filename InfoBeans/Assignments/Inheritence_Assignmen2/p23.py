# 23. Banking Withdrawal System
# Problem Statement

# Withdrawal rules vary by account type.

# Create:

# abstract class Account

# Child:

# SavingsAccount
# CurrentAccount
from abc import ABC, abstractmethod

class Account(ABC):

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    @abstractmethod
    def withdraw(self, amount):
        pass


class SavingsAccount(Account):

    def withdraw(self, amount):

        if self.balance - amount >= 1000:
            self.balance -= amount
            print("Withdrawal successful")
            print("Remaining Balance:", self.balance)

        else:
            print("Insufficient balance")
            print("Minimum balance of 1000 must be maintained")


class CurrentAccount(Account):

    def withdraw(self, amount):

        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
            print("Remaining Balance:", self.balance)

        else:
            print("Insufficient balance")


# Creating objects

s1 = SavingsAccount("Rahul", 5000)
c1 = CurrentAccount("Amit", 5000)

print("Savings Account:")
s1.withdraw(4500)

print("\nCurrent Account:")
c1.withdraw(4500)