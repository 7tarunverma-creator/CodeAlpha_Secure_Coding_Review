import hashlib

username = input("Enter username: ")
password = input("Enter password: ")

hashed_input = hashlib.sha256(password.encode()).hexdigest()
stored_password = hashlib.sha256("1234".encode()).hexdigest()

if username == "admin" and hashed_input == stored_password:
    print("Login successful")
else:
    print("Login failed")