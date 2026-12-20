# 10. Write a Java program to create a class called "Student" with a name, grade, and courses attributes, and methods to add and remove courses.
class Student:
    def __init__(self,name,grade,courses):
        self.__name=name
        self.__grade=grade
        self.__courses=courses

    def add_courses(self,course):
        self.__courses.append(course)
        print(course,'Course added successfully!!')

    def remove_courses(self,course):
        if course in self.__courses:
            self.__courses.remove(course)
            print(course,'Removed successfully!!')
        else:
            print('Course not found')

    def dispaly(self):
        print(f'Name of student is "{self.__name}" ,its grades is "{self.__grade}" and its courses are "{self.__courses}" ')
    

s1=Student('prachi','A',['python','sql','dbms'])
s1.add_courses('Machine Learning')
s1.remove_courses('sql')
s1.dispaly()  
