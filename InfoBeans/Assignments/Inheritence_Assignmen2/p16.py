from abc import ABC, abstractmethod

class Patient(ABC):

    def __init__(self, name, days):
        self.name = name
        self.days = days

    @abstractmethod
    def calculate_bill(self):
        pass


class GeneralPatient(Patient):

    def calculate_bill(self):
        return self.days * 2000


class ICUPatient(Patient):

    def calculate_bill(self):
        return self.days * 8000


class EmergencyPatient(Patient):

    def calculate_bill(self):
        return self.days * 5000


p1 = GeneralPatient("Rahul", 3)
p2 = ICUPatient("Amit", 2)
p3 = EmergencyPatient("Priya", 1)

print("General Patient Bill:", p1.calculate_bill())
print("ICU Patient Bill:", p2.calculate_bill())
print("Emergency Patient Bill:", p3.calculate_bill())