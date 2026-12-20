import os
from datetime import datetime, timedelta

BOOK_FILE = "books.txt"
MEMBER_FILE = "members.txt"
TRANSACTION_FILE = "transactions.txt"

FINE_PER_DAY = 5
ISSUE_DAYS = 7


# Read data from files
def read_file(filename):
    if not os.path.exists(filename):
        return []

    with open(filename, "r") as file:
        return [line.strip() for line in file if line.strip()]


# Add a new book
def add_book():
    book_id = input("Enter Book ID: ")

    books = read_file(BOOK_FILE)

    if any(b.split("|")[0] == book_id for b in books):
        print("Book ID already exists.")
        return

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    with open(BOOK_FILE, "a") as file:
        file.write(f"{book_id}|{title}|{author}|1\n")

    print("Book added successfully.")


# Register a member
def add_member():
    member_id = input("Enter Member ID: ")

    members = read_file(MEMBER_FILE)

    if any(m.split("|")[0] == member_id for m in members):
        print("Member ID already exists.")
        return

    name = input("Enter Member Name: ")

    with open(MEMBER_FILE, "a") as file:
        file.write(f"{member_id}|{name}\n")

    print("Member registered successfully.")


# Display all books
def display_books():
    books = read_file(BOOK_FILE)

    print("\n========== BOOK DETAILS ==========")

    if not books:
        print("No books found.")
        return

    for book in books:
        book_id, title, author, available = book.split("|")

        status = "Available" if available == "1" else "Issued"

        print("Book ID:", book_id)
        print("Title:", title)
        print("Author:", author)
        print("Status:", status)
        print("--------------------------------")


# Issue a book
def issue_book():
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    books = read_file(BOOK_FILE)
    members = read_file(MEMBER_FILE)

    if not any(m.split("|")[0] == member_id for m in members):
        print("Member not found.")
        return

    # Check whether the book is already issued
    if any(
        t.split("|")[0] == "ISSUE"
        and t.split("|")[1] == book_id
        and t.split("|")[2] == member_id
        and t.split("|")[5] == "-"
        for t in read_file(TRANSACTION_FILE)
    ):
        print("This book is already issued to this member.")
        return

    updated_books = []
    found = False

    for book in books:
        bid, title, author, available = book.split("|")

        if bid == book_id:
            found = True

            if available == "0":
                print("Book is not available.")
                return

            available = "0"

        updated_books.append(
            f"{bid}|{title}|{author}|{available}"
        )

    if not found:
        print("Book not found.")
        return

    issue_date = datetime.now().date()
    due_date = issue_date + timedelta(days=ISSUE_DAYS)

    with open(BOOK_FILE, "w") as file:
        for book in updated_books:
            file.write(book + "\n")

    with open(TRANSACTION_FILE, "a") as file:
        file.write(
            f"ISSUE|{book_id}|{member_id}|"
            f"{issue_date}|{due_date}|-\n"
        )

    print("Book issued successfully.")
    print("Due Date:", due_date)


# Return a book
def return_book():
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    books = read_file(BOOK_FILE)
    transactions = read_file(TRANSACTION_FILE)

    # Find the active issue transaction
    active_issue = None

    for transaction in transactions:
        data = transaction.split("|")

        if (
            data[0] == "ISSUE"
            and data[1] == book_id
            and data[2] == member_id
            and data[5] == "-"
        ):
            active_issue = data

    if active_issue is None:
        print("No active issue record found.")
        return

    # Calculate overdue fine
    due_date = datetime.strptime(
        active_issue[4], "%Y-%m-%d"
    ).date()

    return_date = datetime.now().date()

    overdue_days = max(0, (return_date - due_date).days)
    fine = overdue_days * FINE_PER_DAY

    # Update book availability
    updated_books = []
    found = False

    for book in books:
        bid, title, author, available = book.split("|")

        if bid == book_id:
            found = True
            available = "1"

        updated_books.append(
            f"{bid}|{title}|{author}|{available}"
        )

    if not found:
        print("Book not found.")
        return

    with open(BOOK_FILE, "w") as file:
        for book in updated_books:
            file.write(book + "\n")

    # Update transaction history
    updated_transactions = []

    for transaction in transactions:
        data = transaction.split("|")

        if (
            data[0] == "ISSUE"
            and data[1] == book_id
            and data[2] == member_id
            and data[5] == "-"
        ):
            data[5] = str(return_date)

        updated_transactions.append("|".join(data))

    with open(TRANSACTION_FILE, "w") as file:
        for transaction in updated_transactions:
            file.write(transaction + "\n")

    with open(TRANSACTION_FILE, "a") as file:
        file.write(
            f"RETURN|{book_id}|{member_id}|"
            f"{return_date}|{overdue_days}|{fine}\n"
        )

    print("Book returned successfully.")
    print("Overdue Days:", overdue_days)
    print("Fine Amount: Rs.", fine)


# Display transaction history
def transaction_history():
    transactions = read_file(TRANSACTION_FILE)

    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print(transaction.replace("|", "  "))


# Main menu
while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Display Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Transaction History")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        add_member()

    elif choice == "3":
        display_books()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        transaction_history()

    elif choice == "7":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid choice. Please try again.")



