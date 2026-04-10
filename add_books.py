from utils import books

def add():
    book_name=input("Enter the book name to be added:-").strip().upper()
    books.append(book_name)
    print(f"Book-{book_name} added successfully.")