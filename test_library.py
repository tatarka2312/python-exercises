import pytest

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


def test_find_by_author():
    library = Library()
    first = Book("1984", "Оруэлл")
    second = Book("Скотный двор", "Оруэлл")
    other = Book("Дюна", "Герберт")

    library.add_book(first)
    library.add_book(second)
    library.add_book(other)

    assert library.find_by_author("  оруэлл  ") == [first, second]
    assert library.find_by_author("Неизвестный автор") == []


def test_book_validation():
    with pytest.raises(ValueError):
        Book("   ", "Оруэлл")

    with pytest.raises(ValueError):
        Book("1984", "   ")
