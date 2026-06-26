import re

def check_password_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 2
    else:
        print(" Password should be at least 8 characters long")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        print(" Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        print(" Add lowercase letters")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        print(" Add numbers")

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2
    else:
        print("Add special characters")

    # Strength result
    if score <= 3:
        print(" Weak Password")
    elif score <= 6:
        print(" Medium Password")
    else:
        print(" Strong Password")

# Run program
password = input("Enter your password: ")
check_password_strength(password)                              
input("enter to exit")