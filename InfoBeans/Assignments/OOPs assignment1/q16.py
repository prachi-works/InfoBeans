# 6. Write a Java program to create a class called "Employee" with a name, job title, and salary attributes, and methods to calculate and update salary.
class Employee:
    def __init__(self,name,job_title,salary):
        self.__name=name
        self.__job_title=job_title
        self.__salary=salary

    def Calculate_salary(self,increment): #here calculate salary as hr will say to us to what will your salary become if we give 10000 extra the calculate ,not update in original salary
        new_salary=self.__salary+increment
        return new_salary

    def Update_salary(self,increment): #now hr confirm your increment then you add to origin salary
        self.__salary=self.__salary + increment
        return self.__salary

    def display(self):
        return self.__name,self.__job_title,self.__salary
e1=Employee('Prachi','Python Developer',30000)

print('Employee Details :',e1.display())
print('Calculated Salary:',e1.Calculate_salary(5000))
print('Updated Salary:',e1.Update_salary(5000))
print('Final Details :',e1.display())