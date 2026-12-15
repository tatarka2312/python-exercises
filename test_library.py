
from library import Book, Library


def test_add_and_count():
    lib = Library()
    lib.add_book(Book("1984", "Оруэлл"))
    lib.add_book(Book("Дюна", "Герберт"))
    assert lib.available_count() == 2


def test_borrow_book():
    lib = Library()
    lib.add_book(Book("1984", "Оруэлл"))
    lib.add_book(Book("Дюна", "Герберт"))

    assert lib.borrow_book("1984") == True
    assert lib.borrow_book("1984") == False
    assert lib.available_count() == 1


def test_return_book():
    lib = Library()
    lib.add_book(Book("1984", "Оруэлл"))
    lib.add_book(Book("Дюна", "Герберт"))

    lib.borrow_book("1984")

    assert lib.return_book("1984") == True
    assert lib.available_count() == 2
    assert lib.return_book("1984") == False
