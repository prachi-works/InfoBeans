# Circle Geometry
# Create a class Circle with field radius.
# Use a setter to assign radius. Add methods to compute area and circumference.
class Circle:
    def __init__(self,radius):
        self.__radius=radius

    def area(self):
        area=self.__radius * self.__radius
        return area

    def circumference(self):
        circumference=int(2 * 3.14 * self.__radius)
        return circumference
C1=Circle(5)
print(f'Area of Circle is {C1.area()} and Circumference of Circle is {C1.circumference()}')