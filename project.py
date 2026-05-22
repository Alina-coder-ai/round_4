

for i in range(5):
    user_name = input("Enter your name: ")
    password = input("Enter your password: ")
    if user_name == "admin" and password == "password123":
        print("Login successful!")
        break
    else:
        print("Invalid credentials. Please try again.")

else:
    print("Too many failed attempts. Access denied.")