accounts = {}

def create_account():
    name = input("Enter account name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

if name in accounts:
    print("Account already exists.")
    return

    accounts[name] = 0
    print("Account created successfully!")
while True:
    print("\nWelcome to Hesam Bank")
    print("1. Create Account")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        break
    else:
        print("Invalid choice.")
