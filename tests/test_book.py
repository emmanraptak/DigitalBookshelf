import pytest

from src.book import Book
from src.reading_status import ReadingStatus


@pytest.fixture
def example_book():
    return Book(
        title="Dune",
        author="Frank Herbert",
        isbn10="0801950775",
        isbn13="9780143111580",
        year_published=1965,
        status=ReadingStatus.READ,
    )


def test_book_title(example_book):
    assert example_book.title == "Dune"


def test_book_author(example_book):
    assert example_book.author == "Frank Herbert"


def test_book_isbn10(example_book):
    assert example_book.isbn10 == "0801950775"


def test_book_isbn13(example_book):
    assert example_book.isbn13 == "9780143111580"


def test_book_year_published(example_book):
    assert example_book.year_published == 1965


def test_book_status(example_book):
    assert example_book.status == ReadingStatus.READ
