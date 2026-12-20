# 11. Write a Java program to create a class called "Library" with a collection of books and methods to add and remove books.
class Library:
    def __init__(self,books):
        self.__books=books

    def add_books(self,books):
        self.__books.append(books)
        print('\nBook Added Successfully')

    def remove_books(self,books):
        if books in self.__books:
            self.__books.remove(books)
            print('\nBook removed successfully')
        else:
            print('Book not found')

    def display(self):
        print('Available books are :',self.__books)
b1=Library(['python','ml','AI'])
b1.display()

b1.add_books('JavaScript')
b1.display()

b1.remove_books('ml')
b1.display()

