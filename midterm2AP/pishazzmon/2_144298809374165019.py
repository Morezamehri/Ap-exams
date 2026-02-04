import sqlite3

conn = sqlite3.connect('library.db')
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS books(
    ID INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER,
    pages INTEGER)
''')
conn.commit()

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "pages": 310},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "pages": 281},
    {"id": 3, "title": "1984", "author": "George Orwell", "year": 1949, "pages": 328},
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813, "pages": 279},
    {"id": 5, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "pages": 180}
]

for book in books:
    cur.execute('''
        INSERT OR IGNORE INTO books (ID, title, author, year, pages)
        VALUES (?, ?, ?, ?, ?)
    ''', (book['id'], book['title'], book['author'], book['year'], book['pages']))

cur.execute('SELECT * FROM books')
print(" All Books:")
print(cur.fetchall())

cur.execute('SELECT * FROM books WHERE author = ?', ("Jane Austen",))
print(" Books by Jane Austen:")
print(cur.fetchall())

cur.execute('UPDATE books SET pages = 200 WHERE ID = 5')

cur.execute('DELETE FROM books WHERE title = "1984"')

conn.commit()
conn.close()
