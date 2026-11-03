# 9. Write a Java program to create a class called "Employee" with a name, salary, and hire date attributes, and a method to calculate years of service.
from datetime import date

class Employee:
    def __init__(self,name,salary,hire_date):
        self.__name=name
        self.__salary=salary
        self.__hire_date=hire_date

    def calcualate_yearOfService(self):
       today = date.today()

       years= today.year - self.__hire_date.year  #2026-2020

       if(today.month,today.day)<(self.__hire_date.month,self.__hire_date.day):  #ex (11,2) <(12,15) true then year suppose 6 the 6-1=5
           years -= 1
           return years
e1=Employee('Prachi',30000,date(2016,12,15))
print('Year of Service is :',e1.calcualate_yearOfService())     