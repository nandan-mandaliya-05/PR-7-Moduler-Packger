import uuid


def menu():
    while True:
        print("\nGenerate Unique Identifiers:")
        print("1. Generate UUID4")
        print("2. Generate Invoice ID")
        print("3. Back to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            print("Generated UUID:", uuid.uuid4())
        elif choice == "2":
            print("Invoice ID: INV-" + str(uuid.uuid4())[:8].upper())
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()
