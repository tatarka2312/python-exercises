
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        return f"«{self.title}» — {self.author} ({'свободна' if self.is_available else 'на руках'})"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and book.is_available:
                book.is_available = False
                return True
        return False

    def return_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_available:
                book.is_available = True
                return True
        return False

    def available_count(self):
        return sum(1 for book in self.books if book.is_available)

if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("1984", "Оруэлл"))
    lib.add_book(Book("Дюна", "Герберт"))

    print(lib.available_count())       # 2
    print(lib.borrow_book("1984"))     # True
    print(lib.borrow_book("1984"))     # False (уже на руках!)
    print(lib.available_count())       # 1
    print(lib.return_book("1984"))     # True
    print(lib.available_count())       # 2