# 8. Write a Java program to create class called "TrafficLight" with attributes for color and duration, and methods to change the color and check for red or green.

class TrafficLight:
    def __init__(self,color,duration):
        self.__color=color
        self.__duration=duration

    def change_color(self,color):
        self.__color=color
        print('Color changed to :',self.__color)

    def is_red(self):
        if self.__color=='red':
            print('STop')
        else:
            print('Light is not red')

    def is_green(self):
        if self.__color=='green':
            print('Go')
        else:
            print('Light is not green')
t1=TrafficLight('red',20)
t1.change_color('yellow')
t1.is_red()
t1.is_green()

 
