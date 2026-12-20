from abc import ABC, abstractmethod

class TaxPayer(ABC):

    @abstractmethod
    def calculate_tax(self, salary):
        pass


class GovernmentEmployee(TaxPayer):

    def calculate_tax(self, salary):
        return salary * 0.05


class PrivateEmployee(TaxPayer):

    def calculate_tax(self, salary):
        return salary * 0.10


class Freelancer(TaxPayer):

    def calculate_tax(self, salary):
        return salary * 0.15


salary = float(input("Enter annual salary: "))

government = GovernmentEmployee()
private = PrivateEmployee()
freelancer = Freelancer()

print("Government Employee Tax =", government.calculate_tax(salary))
print("Private Employee Tax =", private.calculate_tax(salary))
print("Freelancer Tax =", freelancer.calculate_tax(salary))