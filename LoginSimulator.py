def login():
    print("Login successful!")

username = input("Enter your username: ")
password = input("Enter your password: ")  
if username == "admin" and password == "password123":
    login()
else:
    print("Invalid username or password. Please try again.")

