from abc import ABC, abstractmethod

class Customer(ABC):

    @abstractmethod
    def calculate_discount(self, amount):
        pass


class RegularCustomer(Customer):

    def calculate_discount(self, amount):
        return amount * 0.05


class PremiumCustomer(Customer):

    def calculate_discount(self, amount):
        return amount * 0.10


class VIPCustomer(Customer):

    def calculate_discount(self, amount):
        return amount * 0.20


amount = float(input("Enter shopping amount: "))

regular = RegularCustomer()
premium = PremiumCustomer()
vip = VIPCustomer()

print("Regular Customer Discount =", regular.calculate_discount(amount))
print("Premium Customer Discount =", premium.calculate_discount(amount))
print("VIP Customer Discount =", vip.calculate_discount(amount))