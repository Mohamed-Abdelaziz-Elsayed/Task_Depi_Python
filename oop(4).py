class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print(f"Title: {self.title}, Author: {self.author}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        book = Book(title, author)
        self.books.append(book)
        print("Book added successfully!\n")

    def display_books(self):
        if not self.books:
            print("No books in library.\n")
            return
        print("\n--- Library Books ---")
        for book in self.books:
            book.display()
        print()


library = Library()

while True:
    print("library System")
    print("1. add Book")
    print("2. display All Books")
    print("3. exit")

    choice = input("enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.display_books()
    elif choice == "3":
        print("exiting Library System")
        break
    else:
        print("invalid choice!\n")
