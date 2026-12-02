class Book: 
    def __init__(self, title, author, is_available=True):
        self.title = title
        self.author = author
        self.is_available = is_available

    def get_info(self):

        return f"{self.title} by {self.author} - {self.is_available}"

class Library: 
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and book.is_available:
                book.is_available = False
                print(f"You have borrowed '{book.title}'.")
                return
        print(f"'{title}' is not available for borrowing.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_available:
                book.is_available = True
                print(f"You have returned '{book.title}'.")
                return
        print(f"'{title}' was not borrowed from this library.")

    def display_books(self):
        for book in self.books:
            print(book.get_info())

book1 = Book(title="1984", author="George Orwell")
book2 = Book(title="To Kill a Mockingbird", author="Harper Lee")

library = Library()
library.add_book(book1)
library.add_book(book2)
print(type(library))
library.display_books()
library.borrow_book("To Kill a Mockingbird")
library.display_books()
library.return_book("To Kill a Mockingbird")
library.display_books()