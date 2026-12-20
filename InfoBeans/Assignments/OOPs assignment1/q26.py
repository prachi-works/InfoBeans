# 16. Write a Java program to create a class called "Shape" with abstract methods for calculating area and perimeter, and subclasses for "Rectangle", "Circle", and "Triangle".

from abc import ABC,abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod   
    def perimeter(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Triangle(Shape):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s-self.a) * (s-self.b) * (s-self.c))

    def perimeter(self):
        return self.a + self.b + self.c


# Creating objects

r = Rectangle(10, 5)
c = Circle(7)
t = Triangle(3, 4, 5)


# Calculating Rectangle area and perimeter

print("Rectangle Area:", r.area())
print("Rectangle Perimeter:", r.perimeter())


# Calculating Circle area and perimeter

print("Circle Area:", c.area())
print("Circle Perimeter:", c.perimeter())


# Calculating Triangle area and perimeter

print("Triangle Area:", t.area())
print("Triangle Perimeter:", t.perimeter())