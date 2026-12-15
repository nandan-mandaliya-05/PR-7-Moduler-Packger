def create_file():
    name = input("Enter a file name: ")
    open(name, "w").close()
    print("File created Successfully.")


def write_file():
    name = input("Enter a file name: ")
    data = input("Enter a data to write: ")
    with open(name, "w") as f:
        f.write(data)
    print("Data written successfully")


def read_file():
    name = input("Enter a file name: ")
    try:
        with open(name, "r") as f:
            f.seek(0)
            print(f.read())
    except FileNotFoundError:
        print("file not found please enter the correct file name.")


def append_file():
    name = input("Enter a file name: ")
    data = input("Enter a data:")

    try:
        with open(name, "a") as a:
            a.write(data)

    except FileNotFoundError:
        print("file not found please enter the correct file name.")

def menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            create_file()
        elif choice == "2":
            write_file()
        elif choice == "3":
            read_file()
        elif choice == "4":
            append_file()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()