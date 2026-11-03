# 14. Write a Java program to create a class called "School" with attributes for students, teachers, and classes, and methods to add and remove students and teachers, and to create classes.

class School:
    def __init__(self,students,teachers,classes):
        self.__students=students
        self.__teachers=teachers
        self.__classes=classes

    def add_students(self,students):
        self.__students.append(students)
        print('Student added successfully!')

    def remove_students(self,students):
        if students in self.__students:
            self.__students.remove(students)
            print('\nStudent removed successfuly')
        else:
            print('Student not found')

    def add_teachers(self,teachers):
        self.__teachers.append(teachers)
        print('\nTeacher added successfuly')

    def remove_teacher(self,teacher):
        if teacher in self.__teachers:
            self.__teachers.remove(teacher)
            print('\nTeacher removed successfuly')
        else:
            print('\nTeacher not found')

    def create_class(self,class_name):
        self.__classes.append(class_name)
        print('\nClass added successfuly')

    def display(self):
        print(f'\nStudents are :{self.__students}\nTeachers are :{self.__teachers}\nClasses:{self.__classes}')
    
s1=School(
    ['rakhi','prachi'],
    ['shivam','raja'],
    ['class 10','class 12'] 
 )

s1.add_students('AArohi')
s1.display()

s1.remove_students('rakhi')
s1.display()

s1.add_teachers('Neha')
s1.display()

s1.remove_teacher('raja')
s1.display()

s1.create_class('class 11')
s1.display()
