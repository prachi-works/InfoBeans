# 12. Write a Java program to create a class called "Airplane" with a flight number, destination, and departure time attributes, and methods to check flight status and delay.

class Airplane:

    def __init__(self,flight_no,destination,dept_time):
        self.__flight_no=flight_no
        self.__destination=destination
        self.__dept_time=dept_time

    def flight_status(self,current_time):
        if current_time == self.__dept_time:
            print('Flight is Departed on time')

        elif current_time>self.__dept_time:
            delay=current_time-self.__dept_time
            print('Flight is Delayed by ',delay,'hours')
        else:
            print('flight is not departed yet')

    def display(self):
        print(f'Flight no is :{self.__flight_no},destination is {self.__destination},and it departure time is {self.__dept_time}')
f1=Airplane(123,'Dubai',7)
f1.flight_status(8)
f1.display()

 