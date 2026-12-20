# Q17. Online Course Platform
# Question: Create Course, ProgrammingCourse(Course), and PythonCourse(ProgrammingCourse). Add certification functionality.
class Course:
    def __init__(self, title, fee):
        self.__title = title
        self.__fee = fee

    def get_title(self):
        return self.__title

    def get_fee(self):
        return self.__fee


class ProgrammingCourse(Course):
    def show_topics(self):
        print("Programming fundamentals")
        print("Problem solving")


class PythonCourse(ProgrammingCourse):
    def issue_certificate(self, marks):
        if marks >= 50:
            print("Certificate issued")
        else:
            print("Certificate not issued")


course = PythonCourse("Python Programming", 5000)

print("Course:", course.get_title())
print("Fee:", course.get_fee())

course.show_topics()
course.issue_certificate(80)