import json
import os


class User:

    def __init__(self, name: str, user_id: int):
        self.name = name
        self.id = user_id

    def new_user(self):

        # User data checked in read mode
        file = "user_data.json"

        if os.path.exists(file):
            try:
                with open(file, "r") as f:
                    users = json.load(f)

            except json.JSONDecodeError:
                users = []

        else:
            users = []

        # New user input
        user_name = input("Enter your name: ")
        self.name = user_name
        user_id = int(input("Create a 4 numbers desired id: "))
        self.id = user_id
        users.append({
            "Name": user_name,
            "Id": user_id
        })

        # all users
        with open(file, "w") as f:
            json.dump(users, f, indent=4)

        print(
            f"Hi! {user_name}, You are registered in library with id: {user_id}")


user1 = User("Bhart", "101")
user1.new_user()
