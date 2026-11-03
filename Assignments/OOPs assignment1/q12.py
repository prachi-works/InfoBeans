# 2. Write a Java program to create a class called "Dog" with a name and breed attribute. Create two instances of the "Dog" class, set their attributes using the constructor and modify the attributes using the setter methods and print the updated values.

class Dog:

    def __init__(self,name,breed):
        self.__name=name
        self.__breed=breed

    def set_name(self,name):
        self.__name=name

    def set_breed(self,breed):
        self.__breed=breed

    def display(self):
        print(f'Name of dog is "{self.__name}" and the name of its  breed is "{self.__breed}"') 
d1=Dog('Go-Go','Pomerian')
d1.display()  
