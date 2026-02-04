import sqlite3
conn = sqlite3.connect("bookdb.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER
            )
"""
)
cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", ("asghar kosh", "asghar agha", 1970))
conn.commit()
cur.execute("UPDATE books SET year = ? WHERE title = ?", ("asghar kosh", 2009))
conn.commit()
cur.execute("SELECT * FROM books")
rows = cur.fetchall()
for row in rows:
    print(row)
conn.close()
