import requests
import sqlite3

# Step 1: Fetch books from API
url = "https://openlibrary.org/search.json?q=python&limit=10"

response = requests.get(url)
response.raise_for_status()

data = response.json()
books = data.get("docs", [])

# Step 2: Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Step 3: Create books table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER
    )
""")

# Step 4: Clear previous records to avoid duplicates
cursor.execute("DELETE FROM books")

# Step 5: Insert books into database
for book in books:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", [])
    author = ", ".join(authors) if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))

# Step 6: Save changes
connection.commit()

# Step 7: Retrieve and display stored books
cursor.execute("""
    SELECT id, title, author, publication_year
    FROM books
""")

saved_books = cursor.fetchall()

print("\nBooks stored in SQLite database:\n")

for book in saved_books:
    print("ID:", book[0])
    print("Title:", book[1])
    print("Author:", book[2])
    print("Publication Year:", book[3])
    print("---------------------------")

# Step 8: Close database connection
connection.close()