# 5. Write a Java program to create a class called "Book" with attributes for title, author, and ISBN, and methods to add and remove books from a collection.

class Book:
    def __init__(self,title,author,ISBN):
        self.__title=title
        self.__author=author
        self.__ISBN=ISBN
        self.__book=[]

    def set_title(self,title):
        self.__title=title

    def set_author(self,author):
        self.__author=author

    def set_ISBN(self,ISBN):
        self.__ISBN=ISBN

    def add_book(self,book):
       self.__book.append(book)
       return 'Book add successfully...'
        

    def remove_book(self,book):
        if book in self.__book:
            self.__book.remove(book)
            return 'Booked remove successfuly'
        else:
            return 'Book not found'

    def display_books(self):
        return self.__book

b1=Book('Python','Guido','101')
print(b1.add_book('Python'))
print(b1.add_book('Java'))
print(b1.add_book('c++'))
print('Books in library:',b1.display_books())
print(b1.remove_book('Python'))
print('Books in library:',b1.display_books())