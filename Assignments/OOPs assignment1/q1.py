# Employee Record System
# Create a class Employee with private fields: id, name, and salary.
# Use setter methods to assign values. Add a method to display employee details.
class Employee:

    def __init__(self,id,name,salary):
        self.__id=id
        self.__name=name
        self.__salary=salary

    def set_id(self,id):
        self.__id=id
    def set_name(self,name):
        self.__name=name
    def set_salary(self,salary):
        self.__salary=salary

    def display(self):
        print(f'Employee id is {self.__id} ,its name is {self.__name} and its salary is {self.__salary}')
employee1=Employee(1,'Prachi',200000)
employee2=Employee(2,'Aarushi',50000)
employee3=Employee(3,'Parul',10000)
employee1.display()
employee2.display()
employee3.display()