# 7. Password Strength Checker
# Intermediate
# Concepts: Conditions, loops, functions, strings
# Requirements
# •	Accept a password from the user.
# •	Check its length.
# •	Check for uppercase and lowercase letters.
# •	Check for digits and special characters.
# •	Classify it as weak, medium, or strong according to your defined rules.
# Bonus: Display suggestions to improve a weak password.
def password_checker(password):

    upper = False
    lower = False
    digit = False
    special = False

    # Checking password length
    length = len(password) >= 8

    # Checking characters
    for ch in password:

        if ch.isupper():
            upper = True

        elif ch.islower():
            lower = True

        elif ch.isdigit():
            digit = True

        else:
            special = True

    # Counting satisfied conditions
    score = 0

    if length:
        score += 1

    if upper:
        score += 1

    if lower:
        score += 1

    if digit:
        score += 1

    if special:
        score += 1

    # Checking password strength
    if score == 5:
        print("Password Strength: Strong")

    elif score >= 3:
        print("Password Strength: Medium")

    else:
        print("Password Strength: Weak")

    # Suggestions
    print("\nSuggestions:")

    if not length:
        print("- Use at least 8 characters.")

    if not upper:
        print("- Add an uppercase letter.")

    if not lower:
        print("- Add a lowercase letter.")

    if not digit:
        print("- Add at least one digit.")

    if not special:
        print("- Add at least one special character.")


# Taking input
password = input("Enter your password: ")

password_checker(password)