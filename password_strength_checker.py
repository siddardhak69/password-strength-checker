import string
from getpass import getpass

def check_password_strength(password):
    score = 0
    suggestions = []

    common_passwords = {
        "password", "123456", "admin",
        "qwerty", "welcome", "password123"
    }

    if not password.strip():
        return "Invalid", 0, ["Enter a sample password."]

    if password.lower() in common_passwords:
        return "Very Weak", 0, ["Avoid common passwords."]


    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1

    if len(password) < 16:
        suggestions.append("Try using at least 16 characters.")


    if any(char.isupper() for char in password):
        score += 1


    if any(char.islower() for char in password):
        score += 1


    if any(char.isdigit() for char in password):
        score += 1


    if any(char in string.punctuation for char in password):
        score += 1


    patterns = ["1234", "abcd", "qwerty", "password"]

    if any(pattern in password.lower() for pattern in patterns):
        score = max(0, score - 2)
        suggestions.append("Avoid predictable patterns.")


    if len(set(password)) <= 3:
        score = min(score, 1)
        suggestions.append("Avoid repeated characters.")

    if len(password) < 8:
        score = min(score, 1)
    elif len(password) < 12:
        score = min(score, 3)


    if score <= 1:
        strength = "Very Weak"
    elif score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Moderate"
    elif score == 6:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, suggestions


def main():
    print("=" * 40)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 40)
    print("Use sample passwords only.")

    while True:
        password = getpass("\nEnter a sample password: ")

        strength, score, suggestions = check_password_strength(
            password
        )

        print("\n---------- SECURITY REPORT ----------")
        print("Password Length:", len(password))
        print("Strength:", strength)
        print(f"Score: {score}/7")
        print("Rating:", "█" * score + "░" * (7 - score))

        if suggestions:
            print("\nSuggestions:")
            for suggestion in suggestions:
                print("-", suggestion)

        print("-" * 37)

        choice = input("\nCheck another password? (yes/no): ")

        if choice.strip().lower() not in ("yes", "y"):
            print("Thank you for using the checker!")
            break


if __name__ == "__main__":
    main()
