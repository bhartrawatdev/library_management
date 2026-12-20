import json


class Library:
    def __init__(self, book_name: str):
        self.book = book_name

    def avlb_books(self):
        with open("books.json", 'r') as f:
            data = json.load(f)
        return data["books"]

    def issue(self):
        books = self.avlb_books()

        for book in books:
            if self.book.lower() == book.lower():
                books.remove(book)

                with open("books.json", 'w') as f:
                    json.dump({"books": books}, f, indent=2)

                print(f"{book} is issued successfully.")
                return  # stop after issuing

        print("Book is not available.")

    def return_book(self):
        books = self.avlb_books()

        for book in books:
            if self.book == book:
                print(f"The {book} is already in a library.")
                return

        books.append(self.book)
        with open("books.json", "w") as f:
            json.dump({"books": books}, f, indent=2)

        print(f"{self.book} has been returned successfully.")


user1 = Library("Atomic Habits")
user1.return_book()
