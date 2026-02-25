import json
import os
import uuid
from collections import defaultdict

DATA_FILE = "library_data.json"


class Book:
    def __init__(self, book_id, title, author, category, is_issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.is_issued = is_issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "is_issued": self.is_issued
        }

    @staticmethod
    def from_dict(data):
        return Book(
            data["book_id"],
            data["title"],
            data["author"],
            data["category"],
            data["is_issued"]
        )


class Library:
    def __init__(self):
        self.books = {}
        self.load_books()

    def add_book(self, title, author, category):
        book_id = uuid.uuid4().hex[:8]
        self.books[book_id] = Book(book_id, title, author, category)
        self.save_books()
        print("Book added successfully!")

    def search_by_title(self, title):
        results = [b for b in self.books.values() if title.lower() in b.title.lower()]
        self.display_books(results)

    def search_by_author(self, author):
        results = [b for b in self.books.values() if author.lower() in b.author.lower()]
        self.display_books(results)

    def search_by_category(self, category):
        results = [b for b in self.books.values() if category.lower() in b.category.lower()]
        self.display_books(results)

    def issue_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print(" Book not found.")
        elif book.is_issued:
            print("Book is already issued.")
        else:
            book.is_issued = True
            self.save_books()
            print("Book issued successfully!")

    def return_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("Book not found.")
        elif not book.is_issued:
            print("Book is not issued.")
        else:
            book.is_issued = False
            self.save_books()
            print("Book returned successfully!")

    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.is_issued)

        category_counts = defaultdict(int)
        for b in self.books.values():
            category_counts[b.category] += 1

        print("\nLibrary Report")
        print(f"Total Books: {total}")
        print(f"Issued Books: {issued}")
        print(f"Available Books: {total - issued}")
        print("\nBooks by Category:")
        for cat, count in category_counts.items():
            print(f"- {cat}: {count}")
        print()

    def display_books(self, books):
        if not books:
            print("No books found.")
            return
        print("\nResults:")
        for book in books:
            status = "Issued" if book.is_issued else "Available"
            print(f"ID: {book.book_id} | {book.title} by {book.author} | {book.category} | {status}")

    def show_available_books_grouped(self):
        grouped = defaultdict(list)
        for b in self.books.values():
            if not b.is_issued:
                grouped[b.category].append(b)

        print("\nAvailable Books(Grouped by Category):")
        if not grouped:
            print("No available books right now.")
            return

        for category, books in grouped.items():
            print(f"\n{category}")
            for book in books:
                print(f"  - {book.book_id} | {book.title} by {book.author}")

    def save_books(self):
        with open(DATA_FILE, "w") as f:
            json.dump({bid: book.to_dict() for bid, book in self.books.items()}, f, indent=4)

    def load_books(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.books = {bid: Book.from_dict(b) for bid, b in data.items()}


def menu():
    print("""
Library Management System
----------------------------
1. Add Book
2. Search by Title
3. Search by Author
4. Search by Category
5. Issue Book
6. Return Book
7. View Report
8. Exit
""")


def main():
    library = Library()

    library.show_available_books_grouped()

    while True:
        menu()
        choice = input("Choose an option (1-8): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            category = input("Enter category (e.g., Programming, Fiction, Self-Help): ")
            library.add_book(title, author, category)

        elif choice == "2":
            title = input("Enter title keyword: ")
            library.search_by_title(title)

        elif choice == "3":
            author = input("Enter author name: ")
            library.search_by_author(author)

        elif choice == "4":
            category = input("Enter category name: ")
            library.search_by_category(category)

        elif choice == "5":
            book_id = input("Enter book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "6":
            book_id = input("Enter book ID to return: ")
            library.return_book(book_id)

        elif choice == "7":
            library.report()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()


    #BOOK NAMES
    #PSYCHOLOGY
    #Man’s Search for Meaning — Viktor E. Frankl (Psychology)
    #Thinking, Fast and Slow — Daniel Kahneman (Psychology)
    #Mindset — Carol S. Dweck (Psychology)

    #BUSINESS
    #Zero to One — Peter Thiel (Business)
    #The Lean Startup — Eric Ries (Business)
    #Start With Why — Simon Sinek (Business)

    #SCIENCE
    #Brief History of Time — Stephen Hawking (Science)
    #The Code Book — Simon Singh (Technology)
    #Guns, Germs, and Steel — Jared Diamond (Science)

