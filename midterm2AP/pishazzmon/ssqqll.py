import sqlite3

# اتصال به فایل پایگاه داده (اگه نباشه، ساخته میشه)
conn = sqlite3.connect('library.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER,
    pages INTEGER
)
''')
conn.commit()

cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?, ?)", (1, "Book Title", "Author", 2000, 300))

books = [
    (2, "کتاب دوم", "نویسنده دوم", 2010, 200),
    (3, "کتاب سوم", "نویسنده سوم", 2020, 150)
]
cursor.executemany("INSERT INTO books VALUES (?, ?, ?, ?, ?)", books)


cursor.execute("SELECT * FROM books")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.execute("UPDATE books SET pages = 500 WHERE title = ?", ("کتاب دوم",))
conn.commit()

cursor.execute("DELETE FROM books WHERE id = ?", (3,))
conn.commit()

conn.close()
