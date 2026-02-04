# in soal 2 model neveshtam ham baray test ha va ham be sorate mamooli lotfan har do ghesmat ro negah konid
import sqlite3

def create_connection(dbname="library.db"):
    conn = sqlite3.connect(dbname)
    cu = conn.cursor()
    return cu

def create_table(conn):
    cu = conn.cursor()
    cu.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        year INTEGER,
    )
    ''')
    conn.commit()

def insert_book(conn, t):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?)", t)
    conn.commit()

def update_book_year(conn, name, year):
    cursor = conn.cursor()
    cursor.execute(f'UPDATE books SET title = {name} WHERE year = ?', (year,))
    conn.commit()
    
def fetch_all_books(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    return rows

def setup_sample_data(conn):
    books = [
        ("Python Crash Course", "Eric Matthes", 2016),
        ("Automate the Boring Stuff", "Al Sweigart", 2015),
        ("Clean Code", "Robert C. Martin", 2008),
        ("Deep Learning with Python", "François Chollet", 2017)
    ]
    for i in books:
        titel, writer, year = i
        t = (titel, writer, year,)
        insert_book(conn, t)
def run_all(conn):
    create_table(conn)
    setup_sample_data(conn)
    update_book_year(conn, 'clean code', 2009)
    return fetch_all_books(conn)

if __name__ == "__main__":
    books = [
        ("Python Crash Course", "Eric Matthes", 2016),
        ("Automate the Boring Stuff", "Al Sweigart", 2015),
        ("Clean Code", "Robert C. Martin", 2008),
        ("Deep Learning with Python", "François Chollet", 2017)
    ]
    for book in books:
        run_all(book)

#dasti
# import sqlite3
# conn = sqlite3.connect('library.db')
# cursor = conn.cursor()

# cursor.execute('''
# CREATE TABLE IF NOT EXISTS books (
#     id INTEGER PRIMARY KEY,
#     title TEXT,
#     author TEXT,
#     year INTEGER,
# )
# ''')
# conn.commit()

# cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?)", (1, "Book Title", "Author", 2000))

# books = [
#         ("Python Crash Course", "Eric Matthes", 2016),
#         ("Automate the Boring Stuff", "Al Sweigart", 2015),
#         ("Clean Code", "Robert C. Martin", 2008),
#         ("Deep Learning with Python", "François Chollet", 2017)
#     ]
# cursor.executemany("INSERT INTO books VALUES (?, ?, ?, ?)", books)


# cursor.execute(f'UPDATE books SET title = clean code WHERE year = ?', (2009,))
# conn.commit()

# cursor.execute("SELECT * FROM books")
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

# conn.close()