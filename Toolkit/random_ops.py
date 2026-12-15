import random
import string


def random_number():
    try:
        low = int(input("Minimum: "))
        high = int(input("Maximum: "))
        print("Random Number:", random.randint(low, high))
    except ValueError:
        print("Enter valid numbers!")


def random_list():
    try:
        count = int(input("How many numbers: "))
    except ValueError:
        print("Enter a number!")
        return
    print("Random List:", [random.randint(1, 100) for _ in range(count)])


def random_password():
    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Enter a number!")
        return
    chars = string.ascii_letters + string.digits + "@#$%&!"
    password = "".join(random.choice(chars) for _ in range(length))
    print("Generated Password:", password)


def random_otp():
    otp = "".join(random.choice(string.digits) for _ in range(6))
    print("Generated OTP:", otp)


def random_sample():
    names = ["Amit", "Riya", "Karan", "Neha", "Raj", "Pooja"]
    print("Dataset:", names)
    try:
        k = int(input("Sample size: "))
        print("Sample:", random.sample(names, k))
    except ValueError:
        print("Enter a number between 1 and", len(names))


def dice_game():
    you = random.randint(1, 6)
    computer = random.randint(1, 6)
    print("You rolled", you, "- Computer rolled", computer)
    if you > computer:
        print("You win!")
    elif you < computer:
        print("Computer wins!")
    else:
        print("It's a tie!")


def menu():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Random Sampling")
        print("6. Dice Game")
        print("7. Back to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            random_number()
        elif choice == "2":
            random_list()
        elif choice == "3":
            random_password()
        elif choice == "4":
            random_otp()
        elif choice == "5":
            random_sample()
        elif choice == "6":
            dice_game()
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()
