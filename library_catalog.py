class Book:
    def __init__(self, title, author, year):
        if type(year) is not int or year <= 0:
            raise ValueError("Year must be a positive integer.")
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

    def check_out(self):
        self.checked_out = True

    def return_book(self):
        self.checked_out = False

    def __repr__(self):
        status = "Checked out" if self.checked_out else "Available"
        return f"{self.title} by {self.author} ({status})"


class EBook(Book):
    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size_mb = file_size_mb
        self.checkout_count = 0

    def check_out(self):
        self.checkout_count += 1

    def return_book(self):
        if self.checkout_count > 0:
            self.checkout_count -= 1

    def __repr__(self):
        return (
            f"{self.title} by {self.author} "
            f"({self.file_size_mb} MB, "
            f"{self.checkout_count} active checkouts)"
        )


class Catalog:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_by_author(self, author):
        results = []
        for book in self.books:
            if author.lower() == book.author.lower():
                results.append(book)
        return results

    def search_by_title(self, keyword):
        results = []
        for book in self.books:
            if keyword.lower() in book.title.lower():
                results.append(book)
        return results

    def get_available(self):
        available = []
        for book in self.books:
            if not book.checked_out:
                available.append(book)
        return available

    def summary(self):
        print("\nLibrary Catalog Summary")
        print("-----------------------")
        print(f"Total books: {len(self.books)}")
        print(f"Available books: {len(self.get_available())}")
        for book in self.books:
            print(book)


if __name__ == "__main__":
    catalog = Catalog()
    catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
    catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
    catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

    # Search
    results = catalog.search_by_title("python")
    print(results)

    # Check out
    catalog.books[0].check_out()
    available = catalog.get_available()
    print(f"Available: {len(available)} books")
    catalog.summary()

    # Additional tests
    assert catalog.search_by_title("CRASH") == [catalog.books[0]]
    assert catalog.search_by_author("eric matthes") == [catalog.books[0]]
    assert catalog.search_by_title("missing") == []
    assert len(available) == 2
    catalog.books[0].return_book()
    assert len(catalog.get_available()) == 3
    ebook = catalog.books[2]
    ebook.check_out()
    ebook.check_out()
    assert ebook.checkout_count == 2
    assert ebook in catalog.get_available()
    ebook.return_book()
    assert ebook.checkout_count == 1
    ebook.return_book()
    ebook.return_book()
    assert ebook.checkout_count == 0
    for invalid_year in (0, -1, "2025", 2025.5, True):
        try:
            Book("Test", "Author", invalid_year)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid year accepted")
