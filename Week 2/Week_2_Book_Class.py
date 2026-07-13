import datetime

class Book:
    book_count = 0  # Class variable to keep track of the number of books created

    def __init__(self, title, author, pages=100, year_published=datetime.datetime.now().year):
        self.title = title
        self.author = author
        self.pages = pages
        self.year_published = year_published
        Book.book_count += 1

    def info(self):
        """Returns a string with the book's title, author, and number of pages"""
        return f"{self.title} by {self.author}, {self.pages} pages, published in {self.year_published}"

    def is_long(self):
        """Determines if the book is long (more than 300 pages)"""
        return self.pages > 300 #A book is considered long if it has more than 300 pages
    
    def reading_time(self):
        """Calculates the reading time in hours """
        return self.pages / 50  # Assuming an average reading speed of 50 pages per hour
    
    @classmethod
    def get_book_count(cls):
        """Returns the total number of books created"""
        return cls.book_count
    
    def __str__(self):
        """Returns a string representation of the book"""
        return f"'{self.title}' by {self.author}, {self.pages} pages, published in {self.year_published}"
    
    def __repr__(self):
        """Returns a string representation for developers"""
        return f"Book(title='{self.title}', author='{self.author}', pages={self.pages}, year_published={self.year_published})"

# #Creating an instance of the Book class
# book1 = Book("The Hobbit", "J.R.R. Tolkein", 295, 1937)
# book2 = Book("Python Crash Course", "Eric Matthes", 544, 2019)

# #Call the info method 
# # print(book1.info())
# # print(book2.info())

# #Check if the books are long
# print(f"Is '{book1.title}' a long book? {'Yes' if book1.is_long() else 'No'}")
# print(f"Is '{book2.title}' a long book? {'Yes' if book2.is_long() else 'No'}")

# #Calculate the reading time for each book
# print(f"Estimated reading time for '{book1.title}': {book1.reading_time()} hours")
# print(f"Estimated reading time for '{book2.title}': {book2.reading_time()} hours")

# #Display the total number of books created
# print(f"Total number of books created: {Book.book_count}") #Accessing the class variable directly using the class name
# print(f"Total number of books created: {book1.get_book_count()}") #Accessing the class method using the class name

# # Demonstrate the use of __str__ and __repr__ methods
# print(book1)  # Calls the __str__ method
# print(repr(book2))  # Calls the __repr__ method