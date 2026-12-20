# Rectangle Area Calculator
# Create a class Rectangle with fields: length, width.
# Use setters to assign values. Add a method to calculate area.y
class Rectangle:

    def __init__(self,length,width):
        self.__length=length
        self.__width=width

    def area(self):
        area= self.__length * self.__width
        return area
r1=Rectangle(20,30)
print(f'Area of rectangle is: {r1.area()}')
    
