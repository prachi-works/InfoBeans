# 1. Write a Java program to create a class called "Person" with a name and age attribute. Create two instances of the "Person" class, set their attributes using the constructor, and print their name and age.
class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def display(self):
        print(f'Then name Person is "{self.__name}" and age is {self.__age}')
p1=Person('rakhi',23)
p2=Person('prachi',22)
p1.display()
p2.display()