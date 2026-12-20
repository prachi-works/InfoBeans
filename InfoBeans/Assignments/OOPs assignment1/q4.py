
# Car Info Manager
# Create a class Car with fields: brand, model, and year.
# Use setters to assign values. Create a method to print full car info.

class Car: 
    def __init__(self,brand,model,year):
        self.__brand=brand
        self.__model=model
        self.__year=year

    def set_brand(self,brand):
        self.__brand=brand

    def set_model(self,model):
        self.__model=model

    def set_year(self,year):
        self.__year=year

    def display(self):
        print( f'Brand of car is {self.__brand} ,its model is {self.__model} and itsyear {self.__year}')
c1=Car('Toyota','New',2015) 
c2=Car('Motorla','Old',2004) 
c3=Car('Thar','New',2020) 
c1.display()
c2.display()
c3.display()