import sqlite3
from pathlib import Path

from .book import Book

PATH_TO_DB = Path("./data/bookshelf.db")


def connect(path_to_db=PATH_TO_DB) -> sqlite3.Connection:

    connection = None

    if not path_to_db.exists():
        Path(path_to_db).parent.mkdir(parents=True, exist_ok=True)

    try:
        print("Attempting to connect to the database...")
        connection = sqlite3.connect(str(path_to_db))

    except sqlite3.Error as error:
        print("Error connecting to database:", error)

    finally:
        print("Database connected to successfully!")

    return connection


def create_books_table(connection: sqlite3.Connection) -> None:

    # TODO: generalise status based on user input
    # TODO: wrap this call

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS BOOKS (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT,
        isbn10 TEXT UNIQUE,
        isbn13 TEXT UNIQUE,
        year_published INTEGER
        );
        """
    )

    connection.commit()


def close_connection(connection: sqlite3.Connection) -> None:

    print("Attemping to close connection to the database...")
    connection.close()
    print("Connection to database succesfully closed!")


def add_book(connection: sqlite3.Connection, book: Book) -> None:

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO BOOKS (title, author, isbn10, isbn13, year_published) VALUES (?, ?, ?, ?, ?)",
        (book.title, book.author, book.isbn10, book.isbn13, book.year_published),
    )
