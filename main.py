from user import User
from library import Library

while True:
    print("""
        1. Press 1 to to register
        2. Press 2 to check available books
        3. Press 3 to issue a book
        4. Press 4 to return a book
        5. Press 5 to exit
        """)

    user_input = input("Enter a number: ")

    if user_input == "1":
        print("Registration")
        u = User("", 0)
        u.new_user()

    elif user_input == "2":
        book = Library()
        book.avlb_books()

    elif user_input == "5":
        break
