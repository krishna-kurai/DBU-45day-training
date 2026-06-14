# write a program to check login using nested if

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":

    if password == "4321":
        print("Login successful")
    else:
        print("Invalid password")
else:
    print("Invalid username")