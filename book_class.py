class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} by {self.author} ({self.pages} pages)"

    def is_long(self):
        return self.pages > 300


book1 = Book("Door", "Ivan", 273)
book2 = Book("BAck", "Zolf", 458)

print(book1.info())
print(book2.info())

print(book1.is_long())
print(book2.is_long())
