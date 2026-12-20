from abc import ABC, abstractmethod


class Employee(ABC):

    @abstractmethod
    def calculate_attendance(self, present, total):
        pass


class FullTimeEmployee(Employee):

    def calculate_attendance(self, present, total):
        return (present / total) * 100


class PartTimeEmployee(Employee):

    def calculate_attendance(self, present, total):
        return (present / total) * 100


class ContractEmployee(Employee):

    def calculate_attendance(self, present, total):
        return (present / total) * 100


employees = [
    FullTimeEmployee(),
    PartTimeEmployee(),
    ContractEmployee()
]

names = ["Full-Time Employee", "Part-Time Employee", "Contract Employee"]

for name, employee in zip(names, employees):

    present = float(input(f"Enter completed attendance for {name}: "))
    total = float(input(f"Enter total required attendance for {name}: "))

    if total <= 0 or present < 0 or present > total:
        print("Invalid attendance details")

    else:
        percentage = employee.calculate_attendance(present, total)

        print(name, "Attendance =", round(percentage, 2), "%")