# 3. Write a Java program to create a class called "Rectangle" with width and height attributes. Calculate the area and perimeter of the rectangle.
class Rectangle:
    def __init__(self,width,height):
        self.__width=width
        self.__height=height

    def area(self):
        area= self.__width * self.__height
        return area
    def perimeter(self):
        perimeter= 2 * (self.__width + self.__height)
        return perimeter
r1=Rectangle(30,60)
print(f'The area of rectangle is:{r1.area()}\n The perimeter of rectangle is :{r1.perimeter()}')

