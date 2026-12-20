# 27. Game Character Attack System
# Problem Statement

# Game characters attack differently.

# Create:

# abstract class Character

# Child:

# Archer
# Warrior
# Mage
from abc import ABC, abstractmethod

class Character(ABC):

    def __init__(self, name, health):
        self.name = name
        self.health = health

    @abstractmethod
    def attack(self):
        pass


class Archer(Character):

    def attack(self):
        print(self.name, "attacks using a bow and arrow")
        print("Damage: 30")


class Warrior(Character):

    def attack(self):
        print(self.name, "attacks using a sword")
        print("Damage: 50")


class Mage(Character):

    def attack(self):
        print(self.name, "attacks using magic spells")
        print("Damage: 70")


# Creating objects

a1 = Archer("Robin", 100)
w1 = Warrior("Thor", 150)
m1 = Mage("Merlin", 80)

a1.attack()

print()

w1.attack()

print()

m1.attack()