import sqlite3

# Creates and returns a connection to the SQLite database
def create_connection(dbname="library.db"):
    # TODO:
    # Use sqlite3.connect() to connect to the database with the given name.
    # If the file doesn't exist, it will be created.
    return conn

# Creates the "books" table in the database (if it doesn't already exist)
def create_table(conn):
    # TODO:
    # Define a SQL query using triple quotes ('''...''') to create the table.
    # The table should have four columns: id (INTEGER PRIMARY KEY),
    # title (TEXT), author (TEXT), and year (INTEGER).
    # Execute the query using conn.execute(query)
    # Don’t forget to commit the changes using conn.commit()
    pass

# Inserts a new book record into the "books" table
def insert_book(conn, book_data):
    # TODO:
    # book_data is a tuple like: ("Title", "Author", Year)
    # Write an INSERT INTO statement with placeholders (?, ?, ?)
    # Use conn.execute(query, book_data)
    # Then commit the transaction
    pass

# Updates the year of a book based on its title
def update_book_year(conn, title, new_year):
    # TODO:
    # Write an UPDATE query to set year = new_year where title = given title
    # Use placeholders (?, ?) and pass parameters as a tuple
    # Execute the query and commit the transaction
    pass

# Retrieves all rows from the "books" table
def fetch_all_books(conn):
    # TODO:
    # Create a cursor from the connection using conn.cursor()
    # Execute a SELECT * FROM books query
    # Fetch all results using cursor.fetchall() and return them
    return # TODO

# Inserts a predefined list of books into the database
def setup_sample_data(conn):
    # This list contains 4 books with (title, author, year)
    books = [
        ("Python Crash Course", "Eric Matthes", 2016),
        ("Automate the Boring Stuff", "Al Sweigart", 2015),
        ("Clean Code", "Robert C. Martin", 2008),
        ("Deep Learning with Python", "François Chollet", 2017)
    ]
    # Insert each book into the database using insert_book()
    for book in books:
        insert_book(conn, book)

# Runs all steps in order: connect, create table, insert data, update, fetch
def run_all():
    # TODO:
    # 1. Connect to the database
    # 2. Create the books table
    # 3. Insert sample data
    # 4. Update the year for "Clean Code" to 2009
    # 5. Fetch and return all records from the table
    return # TODO

# Entry point of the script: runs all and prints results
if __name__ == "__main__":
    # TODO:
    # Call run_all() and store the result in books
    # Loop through books and print each row
    for book in books:
        print(book)
