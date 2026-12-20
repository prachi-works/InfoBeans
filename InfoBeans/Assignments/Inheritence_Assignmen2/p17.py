# 17. Smart Appliance Controller
# Problem Statement

# Different appliances behave differently.

# Create:

# abstract class Appliance

# Child:

# Fan
# AC
# WashingMachine
from abc import ABC, abstractmethod

class Appliance(ABC):

    def __init__(self, brand):
        self.brand = brand

    @abstractmethod
    def operate(self):
        pass


class Fan(Appliance):

    def operate(self):
        print(self.brand, "Fan is rotating")


class AC(Appliance):

    def operate(self):
        print(self.brand, "AC is cooling the room")


class WashingMachine(Appliance):

    def operate(self):
        print(self.brand, "Washing Machine is washing clothes")


# Objects

f1 = Fan("Crompton")
a1 = AC("LG")
w1 = WashingMachine("Samsung")

f1.operate()
a1.operate()
w1.operate()