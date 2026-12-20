class Student:
    def __init__(self, roll_number, name):
        self.roll_number = roll_number
        self.name = name

    def display(self):
        print(self.roll_number, self.name)


class Classroom:
    def __init__(self, class_name, class_teacher):
        self.class_name = class_name
        self.class_teacher = class_teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, roll_number):
        for student in self.students:
            if student.roll_number == roll_number:
                self.students.remove(student)
                return True
        return False

    def display_class(self):
        print("Class:", self.class_name)
        print("Class teacher:", self.class_teacher)
        print("Class strength:", len(self.students))
        for student in self.students:
            student.display()


if __name__ == "__main__":
    classroom = Classroom("10-A", "Mrs Sharma")
    classroom.add_student(Student(1, "Aman"))
    classroom.add_student(Student(2, "Neha"))
    classroom.display_class()
    classroom.remove_student(1)
    classroom.display_class()
