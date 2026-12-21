import unittest

from book_catalog import BookCatalog


class TestBookCatalog(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = BookCatalog()
        self.catalog.add_book("Clean Code", "Robert Martin", 2008)
        self.catalog.add_book("Fluent Python", "Luciano Ramalho", 2022)
        self.catalog.add_book("Python Crash Course", "Eric Matthes", 2019)

    def test_list_books_returns_all_entries(self) -> None:
        books = self.catalog.list_books()
        self.assertEqual(len(books), 3)

    def test_add_book_validates_empty_fields(self) -> None:
        with self.assertRaises(ValueError):
            self.catalog.add_book("", "Author", 2024)


if __name__ == "__main__":
    unittest.main()
