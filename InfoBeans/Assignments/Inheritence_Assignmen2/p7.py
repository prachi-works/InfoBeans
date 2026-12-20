from abc import ABC, abstractmethod

class Ride(ABC):

    @abstractmethod
    def calculate_fare(self, distance):
        pass


class MiniRide(Ride):

    def calculate_fare(self, distance):
        return distance * 10


class SedanRide(Ride):

    def calculate_fare(self, distance):
        return distance * 15


class SUVRide(Ride):

    def calculate_fare(self, distance):
        return distance * 20


distance = float(input("Enter ride distance in km: "))

mini = MiniRide()
sedan = SedanRide()
suv = SUVRide()

print("Mini Ride Fare =", mini.calculate_fare(distance))
print("Sedan Ride Fare =", sedan.calculate_fare(distance))
print("SUV Ride Fare =", suv.calculate_fare(distance))