from abc import ABC, abstractmethod

class Delivery(ABC):

    @abstractmethod
    def calculate_charge(self, distance):
        pass


class BikeDelivery(Delivery):

    def calculate_charge(self, distance):
        return distance * 5


class TruckDelivery(Delivery):

    def calculate_charge(self, distance):
        return distance * 15


class DroneDelivery(Delivery):

    def calculate_charge(self, distance):
        return distance * 20


distance = 10

bike = BikeDelivery()
truck = TruckDelivery()
drone = DroneDelivery()

print("Bike Delivery Charge =", bike.calculate_charge(distance))
print("Truck Delivery Charge =", truck.calculate_charge(distance))
print("Drone Delivery Charge =", drone.calculate_charge(distance))