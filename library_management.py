library = {}

def add_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        print("Book ID already exists!")
        return

    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    library[book_id] = {
        "Title": title,
        "Author": author,
        "Status": "Available"
    }

    print("Book added successfully!")

def view_books():
    if not library:
        print("No books available.")
        return

    for book_id, details in library.items():
        print("\nBook ID:", book_id)
        print("Title:", details["Title"])
        print("Author:", details["Author"])
        print("Status:", details["Status"])

def search_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        print("\nBook Found:")
        print(library[book_id])
    else:
        print("Book not found.")

def issue_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        if library[book_id]["Status"] == "Available":
            library[book_id]["Status"] = "Issued"
            print("Book issued successfully!")
        else:
            print("Book already issued.")
    else:
        print("Book not found.")

def return_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        library[book_id]["Status"] = "Available"
        print("Book returned successfully!")
    else:
        print("Book not found.")

def delete_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        del library[book_id]
        print("Book deleted successfully!")
    else:
        print("Book not found.")

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")