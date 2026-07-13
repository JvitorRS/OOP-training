from Week_2_Book_Class import Book

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)

    def list_books(self):
        return self.books
    
library1 = Library("NSW Library")
book1 = Book("The Hobbit", "J.R.R. Tolkein", 295, 1937)
book2 = Book("Python Crash Course", "Eric Matthes", 544, 2019)
book3 = Book("1984", "George Orwell", 328, 1949)

library1.add_book(book1)
library1.add_book(book2)
library1.add_book(book3)

# Print the list of books in the library
# print(f"Books in {library1.name}:")
# for book in library1.list_books():
#     print(f" - {book.__str__()}")  # Using the __str__ method to display book information

library1.remove_book(book1)

# Print the updated list of books in the library
# print(f"Books in {library1.name}:")
# for book in library1.list_books():
#     print(f" - {book.__str__()}")  # Using the __str__ method to display book information

# Book count
print(f"Total number of books created: {Book.book_count}") #Accessing the class variable directly using the class name
