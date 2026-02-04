import sqlite3
import pytest
from Q4 import *

@pytest.fixture
def in_memory_db():
    conn = sqlite3.connect(":memory:")
    create_table(conn)
    yield conn
    conn.close()


def test_create_table(in_memory_db):
    cursor = in_memory_db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='books'")
    assert cursor.fetchone()[0] == 'books'

def test_insert_book(in_memory_db):
    insert_book(in_memory_db, ("Test Book", "Author A", 2020))
    rows = fetch_all_books(in_memory_db)
    assert len(rows) == 1

def test_fetch_all_books(in_memory_db):
    insert_book(in_memory_db, ("B1", "A1", 2000))
    insert_book(in_memory_db, ("B2", "A2", 2010))
    assert len(fetch_all_books(in_memory_db)) == 2

def test_book_fields_correct(in_memory_db):
    insert_book(in_memory_db, ("TitleX", "AuthorX", 2022))
    book = fetch_all_books(in_memory_db)[0]
    assert book[1] == "TitleX"
    assert book[2] == "AuthorX"
    assert book[3] == 2022

def test_setup_sample_data(in_memory_db):
    setup_sample_data(in_memory_db)
    assert len(fetch_all_books(in_memory_db)) == 4

def test_update_book_year(in_memory_db):
    insert_book(in_memory_db, ("My Book", "Anon", 2000))
    update_book_year(in_memory_db, "My Book", 2024)
    book = fetch_all_books(in_memory_db)[0]
    assert book[3] == 2024

def test_update_non_existing_book(in_memory_db):
    update_book_year(in_memory_db, "NonExist", 2024)
    assert fetch_all_books(in_memory_db) == []

def test_insert_duplicate_titles(in_memory_db):
    insert_book(in_memory_db, ("DUP", "X", 2001))
    insert_book(in_memory_db, ("DUP", "X", 2002))
    assert len(fetch_all_books(in_memory_db)) == 2

def test_year_can_be_zero(in_memory_db):
    insert_book(in_memory_db, ("Ancient Book", "Old One", 0))
    book = fetch_all_books(in_memory_db)[0]
    assert book[3] == 0

def test_run_all_function_creates_output():
    books = run_all()
    assert any(book[1] == "Clean Code" and book[3] == 2009 for book in books)


def test_long_author_name(in_memory_db):
    long_name = "A" * 500
    insert_book(in_memory_db, ("BigTitle", long_name, 2020))
    book = fetch_all_books(in_memory_db)[0]
    assert book[2] == long_name

def test_non_ascii_characters(in_memory_db):
    insert_book(in_memory_db, ("کتاب فارسی", "نویسنده", 1400))
    book = fetch_all_books(in_memory_db)[0]
    assert book[1] == "کتاب فارسی"

def test_insert_many_books(in_memory_db):
    for i in range(100):
        insert_book(in_memory_db, (f"Book{i}", f"Author{i}", 2000+i))
    assert len(fetch_all_books(in_memory_db)) == 100

def test_update_one_of_many(in_memory_db):
    insert_book(in_memory_db, ("Target", "T", 2001))
    insert_book(in_memory_db, ("Other", "O", 2002))
    update_book_year(in_memory_db, "Target", 2099)
    rows = fetch_all_books(in_memory_db)
    assert any(r[1] == "Target" and r[3] == 2099 for r in rows)

def test_empty_title(in_memory_db):
    insert_book(in_memory_db, ("", "NoName", 2021))
    assert fetch_all_books(in_memory_db)[0][1] == ""

def test_year_negative(in_memory_db):
    insert_book(in_memory_db, ("Weird Book", "Strange", -500))
    assert fetch_all_books(in_memory_db)[0][3] == -500

def test_table_persistence_to_file(tmp_path):
    db_path = tmp_path / "testlib.db"
    conn = create_connection(str(db_path))
    create_table(conn)
    insert_book(conn, ("File Book", "File Author", 1999))
    conn.close()
    conn2 = sqlite3.connect(str(db_path))
    rows = conn2.execute("SELECT * FROM books").fetchall()
    assert len(rows) == 1

def test_update_affects_correct_row(in_memory_db):
    setup_sample_data(in_memory_db)
    update_book_year(in_memory_db, "Automate the Boring Stuff", 2022)
    for book in fetch_all_books(in_memory_db):
        if book[1] == "Automate the Boring Stuff":
            assert book[3] == 2022

def test_year_as_large_number(in_memory_db):
    insert_book(in_memory_db, ("Future Book", "AI", 9999))
    assert fetch_all_books(in_memory_db)[0][3] == 9999

def test_update_empty_db(in_memory_db):
    update_book_year(in_memory_db, "Nothing", 2000)
    assert fetch_all_books(in_memory_db) == []

