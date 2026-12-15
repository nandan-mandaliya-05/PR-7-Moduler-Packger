import math


def factorial():
    try:
        n = int(input("\n\tEnter a number for factorial: "))
        print(f"\n\tThe factorial of {n} is:\t{math.factorial(n)}\n")
    except ValueError:
        print("\n\tEnter a whole number (0 or more).\n")


def compound_interest():
    try:
        p = float(input("\n\tEnter principal amount: "))
        r = float(input("\tEnter rate of interest (in %): "))
        t = float(input("\tEnter time (in years): "))
    except ValueError:
        print("\n\tEnter numbers only!\n")
        return
    amount = p * (1 + r / 100) ** t
    print(f"\n\tCompound amount:\t{amount:.2f}\n")


def trigonometry():
    try:
        degree = float(input("\n\tEnter a degree: "))
    except ValueError:
        print("\n\tEnter a number!\n")
        return

    rad = math.radians(degree)
    print(f"\n\tsin:\t{round(math.sin(rad), 4)}")
    print(f"\tcos:\t{round(math.cos(rad), 4)}")
    print(f"\ttan:\t{round(math.tan(rad), 4)}\n")


def area_of_shape():
    print("\n--- Area of Geometric Shapes ---")
    print("\t1. Circle")
    print("\t2. Rectangle")
    print("\t3. Square")
    print("\t4. Triangle")
    try:
        choice = int(input("\nEnter a choice: "))
        if choice == 1:
            radius = float(input("\n\tEnter radius of circle: "))
            area_circle = math.pi * radius * radius
            print(f"\n\tArea of circle:\t{area_circle:.2f}\n")
        elif choice == 2:
            l = float(input("\n\tEnter length: "))
            w = float(input("\tEnter width: "))
            area_rectangle = l * w
            print(f"\n\tArea of rectangle:\t{area_rectangle:.2f}\n")
        elif choice == 3:
            val = float(input("\n\tEnter side of square: "))
            area_square = val**2
            print(f"\n\tArea of square:\t{area_square:.2f}\n")
        elif choice == 4:
            b = float(input("\n\tEnter base: "))
            h = float(input("\tEnter height: "))
            area_triangle = 0.5 * b * h
            print(f"\n\tArea of triangle:\t{area_triangle:.2f}\n")
        else:
            print("\n\tInvalid choice. Please enter a valid choice.\n")
    except ValueError:
        print("\n\tEnter numbers only.\n")


def unit_conversion():
    print("\n--- Unit Conversions ---")
    print("\t1. Km to Miles")
    print("\t2. Celsius to Fahrenheit")
    print("\t3. Fahrenheit to Celsius")
    print("\t4. Kg to Pounds (lb)")
    try:
        choice = int(input("\nEnter a choice: "))
        if choice == 1:
            km = float(input("\n\tEnter km: "))
            miles = km * 0.621371
            print(f"\n\t{km} km ->\t{miles:.2f} miles\n")
        elif choice == 2:
            celsius = float(input("\n\tEnter Celsius: "))
            f = (celsius * 9 / 5) + 32
            print(f"\n\t{celsius} °C ->\t{f:.2f} °F\n")
        elif choice == 3:
            f = float(input("\n\tEnter Fahrenheit: "))
            c = (f - 32) * 5 / 9
            print(f"\n\t{f} °F ->\t{c:.2f} °C\n")
        elif choice == 4:
            kg = float(input("\n\tEnter kg: "))
            lb = kg * 2.20462
            print(f"\n\t{kg} kg ->\t{lb:.2f} lb\n")
        else:
            print("\n\tInvalid choice. Please enter a valid choice.\n")
    except ValueError:
        print("\n\tEnter numbers only.\n")


def menu():
    while True:
        print("\n=== Mathematical Operations ===")
        print("\t1. Calculate Factorial")
        print("\t2. Solve Compound Interest")
        print("\t3. Trigonometric Calculations")
        print("\t4. Area of Geometric Shapes")
        print("\t5. Unit Conversions")
        print("\t6. Back to Main Menu")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            factorial()
        elif choice == "2":
            compound_interest()
        elif choice == "3":
            trigonometry()
        elif choice == "4":
            area_of_shape()
        elif choice == "5":
            unit_conversion()
        elif choice == "6":
            print("\n\tReturning to main menu...\n")
            break
        else:
            print("\n\tInvalid choice!\n")


if __name__ == "__main__":
    menu()
