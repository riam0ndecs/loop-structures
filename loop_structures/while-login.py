#Simulate a login: repeatedly ask for a username and password (hardcoded values) until the user gets both correct.

usrnm = "admin"
passwd = "admin123"
user = input("Enter your username: ")
password = input("Enter your password: ")

while usrnm != user and password != passwd:
    print("Invalid username or password")
    user = input("Enter your username: ")
    password = input("Enter your password: ")
print("Welcome: admin!")