# Git Branching & Merge Request Demo — Book Catalog

A minimal Python project created to practice isolated feature branches, commits, Pull/Merge Requests (PR/MR), code review diffs, and merging changes back into `main`.

## Features

- Add books with title, author, and publication year (`add_book`).
- List all books in the catalog (`list_books`).
- Case-insensitive title search (`search_by_title`).
- Filter books by minimum publication year (`filter_by_year`).

## Running Tests

```bash
python -m unittest discover -s tests -v
```
