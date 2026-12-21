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

    def test_search_by_title_case_insensitive(self) -> None:
        matches = self.catalog.search_by_title("python")
        self.assertEqual(len(matches), 2)

    def test_search_by_title_empty_query(self) -> None:
        self.assertEqual(self.catalog.search_by_title("   "), [])

    def test_filter_by_year(self) -> None:
        recent = self.catalog.filter_by_year(2019)
        self.assertEqual(len(recent), 2)
        self.assertTrue(all(int(book["year"]) >= 2019 for book in recent))


if __name__ == "__main__":
    unittest.main()
