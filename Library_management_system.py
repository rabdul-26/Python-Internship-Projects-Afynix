import json
import os

# Base class
class Item:
    def __init__(self, title):
        self.title = title


# Derived class
class Book(Item):
    def __init__(self, title, author, year):
        super().__init__(title)
        self.author = author
        self.year = year

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year
        }


class Library:
    def __init__(self):
        self.books = []
        self.file_name = "library_data.json"
        self.load_data()

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")
        year = input("Enter year: ")

        book = Book(title, author, year)
        self.books.append(book)
        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        for i, book in enumerate(self.books):
            print(f"{i+1}. {book.title} by {book.author} ({book.year})")

    def search_book(self):
        keyword = input("Enter title to search: ").lower()
        found = False

        for book in self.books:
            if keyword in book.title.lower():
                print(f"Found: {book.title} by {book.author}")
                found = True

        if not found:
            print("No matching book found.")

    def delete_book(self):
        self.view_books()
        index = int(input("Enter book number to delete: ")) - 1

        if 0 <= index < len(self.books):
            removed = self.books.pop(index)
            print(f"{removed.title} deleted successfully!")
        else:
            print("Invalid choice.")

    def update_book(self):
        self.view_books()
        index = int(input("Enter book number to update: ")) - 1

        if 0 <= index < len(self.books):
            book = self.books[index]
            book.title = input("New title: ")
            book.author = input("New author: ")
            book.year = input("New year: ")
            print("Book updated!")
        else:
            print("Invalid choice.")

    def save_data(self):
        data = [book.to_dict() for book in self.books]
        with open(self.file_name, "w") as file:
            json.dump(data, file)

    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                data = json.load(file)
                for item in data:
                    self.books.append(Book(item['title'], item['author'], item['year']))


def main():
    library = Library()

    while True:
        print("\n1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == '1':
            library.add_book()
        elif choice == '2':
            library.view_books()
        elif choice == '3':
            library.search_book()
        elif choice == '4':
            library.update_book()
        elif choice == '5':
            library.delete_book()
        elif choice == '6':
            library.save_data()
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()