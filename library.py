
import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    quantity INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS issued_books (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER,
    student_name TEXT NOT NULL,
    FOREIGN KEY(book_id) REFERENCES books(book_id)
)
""")

conn.commit()


# Add a new book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    cursor.execute(
        "INSERT INTO books (title, author, quantity) VALUES (?, ?, ?)",
        (title, author, quantity)
    )
    conn.commit()
    print("Book added successfully!")


# Display all books
def display_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    print("\n--- BOOK LIST ---")
    for book in books:
        print(book)


# Search for a book
def search_book():
    title = input("Enter book title to search: ")

    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ?",
        ('%' + title + '%',)
    )

    results = cursor.fetchall()

    if results:
        for book in results:
            print(book)
    else:
        print("Book not found.")


# Issue a book
def issue_book():
    book_id = int(input("Enter Book ID: "))
    student = input("Enter student name: ")

    cursor.execute(
        "SELECT quantity FROM books WHERE book_id = ?",
        (book_id,)
    )

    book = cursor.fetchone()

    if book and book[0] > 0:
        cursor.execute(
            "INSERT INTO issued_books (book_id, student_name) VALUES (?, ?)",
            (book_id, student)
        )

        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE book_id = ?",
            (book_id,)
        )

        conn.commit()
        print("Book issued successfully!")
    else:
        print("Book unavailable or invalid Book ID.")


# Return a book
def return_book():
    issue_id = int(input("Enter Issue ID: "))

    cursor.execute(
        "SELECT book_id FROM issued_books WHERE issue_id = ?",
        (issue_id,)
    )

    record = cursor.fetchone()

    if record:
        cursor.execute(
            "UPDATE books SET quantity = quantity + 1 WHERE book_id = ?",
            (record[0],)
        )

        cursor.execute(
            "DELETE FROM issued_books WHERE issue_id = ?",
            (issue_id,)
        )

        conn.commit()
        print("Book returned successfully!")
    else:
        print("Invalid Issue ID.")


# Display issued books
def display_issued():
    cursor.execute("""
        SELECT issued_books.issue_id,
               books.title,
               issued_books.student_name
        FROM issued_books
        JOIN books ON issued_books.book_id = books.book_id
    """)

    records = cursor.fetchall()

    print("\n--- ISSUED BOOKS ---")
    for record in records:
        print(record)


# Main menu
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Display Issued Books")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_book()
    elif choice == '2':
        display_books()
    elif choice == '3':
        search_book()
    elif choice == '4':
        issue_book()
    elif choice == '5':
        return_book()
    elif choice == '6':
        display_issued()
    elif choice == '7':
        print("Thank you for using Library Management System!")
        break
    else:
        print("Invalid choice. Try again.")

conn.close()
