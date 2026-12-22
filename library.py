class Book:
    def __init__(self, title: str, author: str) -> None:
        title = title.strip()
        author = author.strip()

        if not title:
            raise ValueError("Название книги не может быть пустым.")
        if not author:
            raise ValueError("Имя автора не может быть пустым.")

        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self) -> str:
        status = "свободна" if self.is_available else "на руках"
        return f"«{self.title}» — {self.author} ({status})"


class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def borrow_book(self, title: str) -> bool:
        for book in self.books:
            if book.title == title and book.is_available:
                book.is_available = False
                return True
        return False

    def return_book(self, title: str) -> bool:
        for book in self.books:
            if book.title == title and not book.is_available:
                book.is_available = True
                return True
        return False

    def available_count(self) -> int:
        return sum(1 for book in self.books if book.is_available)

    def find_by_author(self, author: str) -> list[Book]:
        search_name = author.strip().casefold()
        return [book for book in self.books if book.author.casefold() == search_name]


if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("  1984  ", "  Оруэлл  "))
    lib.add_book(Book("Дюна", "Герберт"))

    print(lib.available_count())  # 2
    print(lib.borrow_book("1984"))  # True
    print(lib.borrow_book("1984"))  # False
    print(lib.available_count())  # 1
    print(lib.return_book("1984"))  # True
    print(lib.available_count())  # 2

    for book in lib.find_by_author("  оРУЭЛЛ  "):
        print(book)  # «1984» — Оруэлл (свободна)
