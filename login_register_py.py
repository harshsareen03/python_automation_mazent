import os
import json

def load_users(filename):
    if not os.path.exists(filename):
        return {}
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_users(filename, users):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(users, f)

def register_user(filename, username, password):
    users = load_users(filename)
    if username in users:
        return False, "Username already exists."
    users[username] = password
    save_users(filename, users)
    return True, "Registration successful."

def login_user(filename, username, password):
    users = load_users(filename)
    if username in users and users[username] == password:
        return True, "Login successful."
    return False, "Invalid username or password."

if __name__ == "__main__":
    USERS_FILE = "users_py.json"
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            username = input("Enter username: ")
            password = input("Enter password: ")
            success, message = register_user(USERS_FILE, username, password)
            print(message)
        elif choice == '2':
            username = input("Enter username: ")
            password = input("Enter password: ")
            success, message = login_user(USERS_FILE, username, password)
            print(message)
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
