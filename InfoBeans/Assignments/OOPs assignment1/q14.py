# 4. Write a Java program to create a class called "Circle" with a radius attribute. You can access and modify this attribute. Calculate the area and circumference of the circle.
class Circle:
    def __init__(self,radius):
        self.__radius=radius

    def area(self):
        area=self.__radius*self.__radius
        return area

    def circumference(self):
        circumference=2 * 3.14 * self.__radius
        return circumference
c1=Circle(34)
print(f'Area of Circle is {c1.area()} and Circumference of the Circle {c1.circumference()}')

    
        