import json
import os
from datetime import datetime

FILE_NAME = "library.json"


class Library:
    def __init__(self):
        self.books = self.load_books()

    def load_books(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []

    def save_books(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.books, file, indent=4)

    def add_book(self):
        book_id = input("Enter Book ID: ").strip()
        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()

        if not book_id or not title or not author:
            print("All fields are required.")
            return

        if any(book["id"] == book_id for book in self.books):
            print("Book ID already exists.")
            return

        book = {
            "id": book_id,
            "title": title,
            "author": author,
            "status": "Available",
            "issued_to": "",
            "issue_date": ""
        }

        self.books.append(book)
        self.save_books()

        print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n--- Library Books ---")

        for book in self.books:
            print(f"""
Book ID     : {book['id']}
Title       : {book['title']}
Author      : {book['author']}
Status      : {book['status']}
Issued To   : {book['issued_to'] or 'N/A'}
Issue Date  : {book['issue_date'] or 'N/A'}
----------------------------
""")

    def search_book(self):
        keyword = input("Enter book title or author: ").strip().lower()

        found = False

        for book in self.books:
            if (keyword in book["title"].lower()
                    or keyword in book["author"].lower()):

                print(f"""
Book ID : {book['id']}
Title   : {book['title']}
Author  : {book['author']}
Status  : {book['status']}
""")
                found = True

        if not found:
            print("Book not found.")

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ").strip()

        for book in self.books:
            if book["id"] == book_id:

                if book["status"] == "Issued":
                    print("Book is already issued.")
                    return

                student = input("Enter student name: ").strip()

                if not student:
                    print("Student name is required.")
                    return

                book["status"] = "Issued"
                book["issued_to"] = student
                book["issue_date"] = datetime.now().strftime("%Y-%m-%d")

                self.save_books()

                print("Book issued successfully.")
                return

        print("Book ID not found.")

    def return_book(self):
        book_id = input("Enter Book ID to return: ").strip()

        for book in self.books:
            if book["id"] == book_id:

                if book["status"] == "Available":
                    print("Book is already available.")
                    return

                book["status"] = "Available"
                book["issued_to"] = ""
                book["issue_date"] = ""

                self.save_books()

                print("Book returned successfully.")
                return

        print("Book ID not found.")

    def delete_book(self):
        book_id = input("Enter Book ID to delete: ").strip()

        for book in self.books:
            if book["id"] == book_id:

                if book["status"] == "Issued":
                    print("Cannot delete an issued book.")
                    return

                self.books.remove(book)
                self.save_books()

                print("Book deleted successfully.")
                return

        print("Book ID not found.")


def main():
    library = Library()

    while True:
        print("""
=================================
       LIBRARY MANAGEMENT
=================================
1. Add Book
2. View Books
3. Search Book
4. Issue Book
5. Return Book
6. Delete Book
7. Exit
=================================
""")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            library.search_book()

        elif choice == "4":
            library.issue_book()

        elif choice == "5":
            library.return_book()

        elif choice == "6":
            library.delete_book()

        elif choice == "7":
            print("Thank you for using Library Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()