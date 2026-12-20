from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def calculate_fee(self, hours):
        pass


class Bike(Vehicle):

    def calculate_fee(self, hours):
        return hours * 10


class Car(Vehicle):

    def calculate_fee(self, hours):
        return hours * 30


class Bus(Vehicle):

    def calculate_fee(self, hours):
        return hours * 50


hours = int(input("Enter parking hours: "))

bike = Bike()
car = Car()
bus = Bus()

print("Bike Parking Fee =", bike.calculate_fee(hours))
print("Car Parking Fee =", car.calculate_fee(hours))
print("Bus Parking Fee =", bus.calculate_fee(hours))