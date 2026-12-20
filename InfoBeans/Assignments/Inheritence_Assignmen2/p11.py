# 11. Shape Drawing Application
# Problem Statement

# A drawing app supports multiple shapes.

# Create abstract class Shape.

# Child:

# Circle
# Rectangle
# Triangle

# Each implements:

# draw()
# area()
from abc import ABC, abstractmethod
import math

class Shape(ABC):

    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        print("Drawing Circle")

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def draw(self):
        print("Drawing Rectangle")

    def area(self):
        return self.length * self.breadth


class Triangle(Shape):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def draw(self):
        print("Drawing Triangle")

    def area(self):
        return 0.5 * self.base * self.height


circle = Circle(5)
rectangle = Rectangle(10, 5)
triangle = Triangle(8, 6)

shapes = [circle, rectangle, triangle]

for shape in shapes:
    shape.draw()
    print("Area =", round(shape.area(), 2))
    print()