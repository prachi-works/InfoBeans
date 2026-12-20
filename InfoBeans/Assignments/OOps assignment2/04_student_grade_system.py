class Student:
    total_students = 0

    def __init__(self, roll_number, name, math_marks, science_marks, english_marks):
        self.roll_number = roll_number
        self.name = name
        self.math_marks = math_marks
        self.science_marks = science_marks
        self.english_marks = english_marks
        for marks in (math_marks, science_marks, english_marks):
            if not 0 <= marks <= 100:
                raise ValueError("Marks must be between 0 and 100")
        Student.total_students += 1

    def calculate_total(self):
        return self.math_marks + self.science_marks + self.english_marks

    def calculate_percentage(self):
        return self.calculate_total() / 3

    def assign_grade(self):
        percentage = self.calculate_percentage()
        if percentage >= 90:
            return "A"
        elif percentage >= 75:
            return "B"
        elif percentage >= 50:
            return "C"
        return "Fail"

    def display_result(self):
        print("Name:", self.name)
        print("Total:", self.calculate_total())
        print("Percentage:", round(self.calculate_percentage(), 2))
        print("Grade:", self.assign_grade())


if __name__ == "__main__":
    student = Student(1, "Priya", 92, 85, 90)
    student.display_result()
    print("Total students:", Student.total_students)
