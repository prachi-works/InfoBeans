from abc import ABC, abstractmethod

class Loan(ABC):

    @abstractmethod
    def calculate_interest(self, p, t):
        pass


class HomeLoan(Loan):

    def calculate_interest(self, p, t):
        return (p * 8 * t) / 100


class CarLoan(Loan):

    def calculate_interest(self, p, t):
        return (p * 10 * t) / 100


class EducationLoan(Loan):

    def calculate_interest(self, p, t):
        return (p * 5 * t) / 100


p = float(input("Enter loan amount: "))
t = float(input("Enter time in years: "))

if p <= 0 or t <= 0:
    print("Invalid input")

else:

    loans = [HomeLoan(), CarLoan(), EducationLoan()]
    names = ["Home Loan", "Car Loan", "Education Loan"]

    for name, loan in zip(names, loans):

        interest = loan.calculate_interest(p, t)
        total_amount = p + interest

        print("\n", name)
        print("Principal Amount =", p)
        print("Interest Amount =", interest)
        print("Total Amount =", total_amount)