# Student Result Checker
# Create a class Student with fields: name, mathMarks, scienceMarks.
# Use setters to assign values. Add a method getAverage().

class Student:
    def __init__(self,name,mathMarks,scienceMarks):
        self.__name=name
        self.__mathMarks=mathMarks
        self.__scienceMarks=scienceMarks

    def set_name(self,name):
        self.__name=name

    def set_mathMarks(self,mathMarks):
        self.__mathMarks=mathMarks

    def set_scienceMarks(self,scienceMarks):
        self.__scienceMarks=scienceMarks

    def getAverage(self):
        average=(self.__mathMarks+self.__scienceMarks)/2
        return average
s1=Student('AArchi',78,90)
print(f'Average marks of both the subject is {s1.getAverage()}')
