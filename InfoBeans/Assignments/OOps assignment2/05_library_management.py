class Book:
    total_books = 0

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True
        Book.total_books += 1

    def issue_book(self):
        if not self.is_available:
            print("Book is already issued")
            return False
        self.is_available = False
        print("Book issued successfully")
        return True

    def return_book(self):
        if self.is_available:
            print("Book was not issued")
            return False
        self.is_available = True
        print("Book returned successfully")
        return True

    def display_availability(self):
        status = "Available" if self.is_available else "Issued"
        print(self.title, "-", status)


if __name__ == "__main__":
    book = Book(1, "Python Basics", "John")
    book.display_availability()
    book.issue_book()
    book.issue_book()
    book.display_availability()
    book.return_book()
    print("Total books:", Book.total_books)
