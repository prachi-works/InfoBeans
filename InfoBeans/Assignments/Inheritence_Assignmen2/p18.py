# 18. Report Card Generator
# Problem Statement

# Different grading systems exist.

# Create:

# abstract class Student

# Child:

# SchoolStudent
# CollegeStudent

# Each generates grades differently.
from abc import ABC, abstractmethod

class Student(ABC):

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @abstractmethod
    def calculate_grade(self):
        pass


class SchoolStudent(Student):

    def calculate_grade(self):

        if self.marks >= 90:
            return "A+"
        elif self.marks >= 75:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "Fail"


class CollegeStudent(Student):

    def calculate_grade(self):

        if self.marks >= 85:
            return "O"
        elif self.marks >= 75:
            return "A+"
        elif self.marks >= 65:
            return "A"
        elif self.marks >= 55:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "Fail"


# Creating objects

s1 = SchoolStudent("Rahul", 88)
s2 = CollegeStudent("Priya", 88)

print("School Student:", s1.name)
print("Grade:", s1.calculate_grade())

print("\nCollege Student:", s2.name)
print("Grade:", s2.calculate_grade())