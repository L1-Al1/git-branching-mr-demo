"""Book catalog module with search and year filtering (feature branch)."""

from typing import Dict, List


class BookCatalog:
    """Manages a collection of book records."""

    def __init__(self) -> None:
        self._books: List[Dict[str, object]] = []

    def add_book(self, title: str, author: str, year: int) -> Dict[str, object]:
        clean_title = title.strip()
        clean_author = author.strip()
        if not clean_title or not clean_author:
            raise ValueError("Title and author are required.")
        book: Dict[str, object] = {
            "id": len(self._books) + 1,
            "title": clean_title,
            "author": clean_author,
            "year": int(year),
        }
        self._books.append(book)
        return book

    def list_books(self) -> List[Dict[str, object]]:
        return list(self._books)

    def search_by_title(self, keyword: str) -> List[Dict[str, object]]:
        query = keyword.strip().lower()
        if not query:
            return []
        return [book for book in self._books if query in str(book["title"]).lower()]

    def filter_by_year(self, min_year: int) -> List[Dict[str, object]]:
        return [book for book in self._books if int(book["year"]) >= min_year]
