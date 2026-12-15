import importlib
from Toolkit import date_time, mathamtical, random_ops, uuid_ops, file_handle


def explore_module():
    name = input("Enter module name to explore: ")
    try:
        module = importlib.import_module(name)
    except ImportError:
        try:
            module = importlib.import_module("toolkit." + name)
        except ImportError:
            print("Module not found!")
            return
    print("Available Attributes in", name, "module:")
    print(dir(module))


def main():
    while True:
        print("\n==========================")
        print("Welcome to Multi-Utility Toolkit")
        print("==========================")
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("==========================")
        choice = input("Enter your choice: ")
        if choice == "1":
            date_time.menu()
        elif choice == "2":
            mathamtical.menu()
        elif choice == "3":
            random_ops.menu()
        elif choice == "4":
            uuid_ops.menu()
        elif choice == "5":
            file_handle.menu()
        elif choice == "6":
            explore_module()
        elif choice == "7":
            print("Thank you for using the Multi-Utility Toolkit!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
