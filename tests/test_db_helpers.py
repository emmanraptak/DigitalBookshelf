import sqlite3
from pathlib import Path

import pytest

import src.db_helpers as db
from src.book import Book
from src.reading_status import ReadingStatus

TMP_DB_PATH = Path("tmp.db")


@pytest.fixture
def example_connection() -> sqlite3.Connection:
    return db.connect(TMP_DB_PATH)


@pytest.fixture
def example_book() -> Book:
    return Book(
        title="Dune",
        author="Frank Herbert",
        isbn10="0801950775",
        isbn13="9780143111580",
        year_published=1965,
        status=ReadingStatus.READ,
    )


def test_connect_is_connection(example_connection: sqlite3.Connection):
    assert isinstance(example_connection, sqlite3.Connection)


def test_connect_fails_with__null_path():
    with pytest.raises(AttributeError):
        db.connect(None)


def test_create_books_table(example_connection: sqlite3.Connection):
    db.create_books_table(example_connection)
    query = """
        SELECT 1
        FROM sqlite_master
        WHERE type = 'table'
            AND name = ? COLLATE NOCASE
        LIMIT 1
    """
    result = example_connection.execute(query, ("BOOKS",)).fetchone()
    assert result is not None


def test_add_book(example_connection: sqlite3.Connection, example_book: Book):
    db.add_book(example_connection, example_book)
    query = """
        SELECT *
        FROM BOOKS
        WHERE title = ?
            AND author = ?
            AND isbn10 = ?
            AND isbn13 = ?
            AND year_published = ?
    """
    result = example_connection.execute(
        query,
        (
            example_book.title,
            example_book.author,
            example_book.isbn10,
            example_book.isbn13,
            example_book.year_published,
        ),
    )
    assert result is not None


def test_close_connection(example_connection: sqlite3.Connection):
    db.close_connection(connection=example_connection)

    # Should raise an error when executing query
    # after closing db connection
    with pytest.raises(sqlite3.ProgrammingError):
        example_connection.execute("SELECT *")
