from abc import ABC, abstractmethod

class Exam(ABC):

    @abstractmethod
    def calculate_grade(self, marks):
        pass


class MCQExam(Exam):

    def calculate_grade(self, marks):

        if marks >= 80:
            return "A"
        elif marks >= 60:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "F"


class PracticalExam(Exam):

    def calculate_grade(self, marks):

        if marks >= 75:
            return "A"
        elif marks >= 50:
            return "B"
        elif marks >= 35:
            return "C"
        else:
            return "F"


class VivaExam(Exam):

    def calculate_grade(self, marks):

        if marks >= 85:
            return "A"
        elif marks >= 65:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "F"


mcq = MCQExam()
practical = PracticalExam()
viva = VivaExam()

print("MCQ Grade:", mcq.calculate_grade(85))
print("Practical Grade:", practical.calculate_grade(70))
print("Viva Grade:", viva.calculate_grade(90))