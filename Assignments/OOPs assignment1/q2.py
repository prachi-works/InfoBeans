
# Book Library
# Create a class Book with fields: title, author, and price.
# Use setters to assign values and a method to print book details.

class Library:
    def __init__(self,title,author,price):
        self.__title=title
        self.__author=author
        self.__price=price

    def set_title(self,title):
        self.__title = title

    def set_author(self,author):
        self.__author=author

    def set_price(self,price):
        self.__price=price

    def display(self):
        print(f'The Book title is "{self.__title}" ,author is "{self.__author}" ,price is Rs. {self.__price}')

b1=Library('7 Habit of High Effective People','Stephen Covey',500)
b2=Library('Awareness','Anthony De mello',1000)
b3=Library('The Price','Niccolo Machiavelli',1500)
b1.display()
b2.display()
b3.display()
