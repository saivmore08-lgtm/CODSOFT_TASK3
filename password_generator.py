import secrets
import string

print("===== PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))

    if length <= 0:
        print("Password length must be greater than zero.")

    else:
        print("\nSelect Password Complexity:")
        print("1. Letters only")
        print("2. Letters and Numbers")
        print("3. Letters, Numbers and Symbols")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            groups = [string.ascii_letters]

        elif choice == "2":
            groups = [string.ascii_letters, string.digits]

        elif choice == "3":
            groups = [
                string.ascii_lowercase,
                string.ascii_uppercase,
                string.digits,
                string.punctuation
            ]

        else:
            print("Invalid choice!")
            groups = []

        if groups:
            if length < len(groups):
                print("Password length is too short for this complexity.")

            else:
                characters = "".join(groups)

                password = [
                    secrets.choice(group) for group in groups
                ]

                for i in range(length - len(password)):
                    password.append(secrets.choice(characters))

                secrets.SystemRandom().shuffle(password)

                print("\nGenerated Password:", "".join(password))

except ValueError:
    print("Error! Please enter a valid number.")
