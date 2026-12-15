import datetime, time

d_t = datetime.datetime.now()


def time_date():
    global d_t
    d_time = d_t.strftime("%Y-%m-%d %I:%M:%S %p")
    print(d_time)


def differ_betw_two_dates():

    date_1 = input("Enter a date 1 (YYYY-MM-DD): ")
    date_2 = input("Enter a date 2 (YYYY-MM-DD): ")

    d1 = datetime.datetime.strptime(date_1, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(date_2, "%Y-%m-%d")

    date = d2 - d1

    print("Difference:", date.days, "days")


def format_date():
    while True:
        global d_t

        print("Choose the formats:")
        print("1. Current(today) date formet")
        print("2. Other date format")
        print("3. Back to menu")

        choice = input("Enter a choice:")

        if choice == "1":
            print("1. DD-MM-YYYY")
            print("2. Month day, Year")
            print("3. Date with day")

            option = input("Enter a option of date format: ")

            if option == "1":

                date_f1 = d_t.strftime("%d-%m-%Y")
                print(date_f1)

            elif option == "2":
                date_f2 = d_t.strftime("%B %d, %Y")
                print(date_f2)

            elif option == "3":
                date_f3 = d_t.strftime("%d %b, %Y (%A)")
                print(date_f3)

            else:
                print("Invalid option, Please try again.")

        elif choice == "2":
            print("1. DD-MM-YYYY")
            print("2. Month day, Year")
            print("3. Date with day")

            option = input("Enter a option of date format: ")

            if option == "1":
                date = input("Enter a date (YYYY-MM-DD): ")

                date_fm1 = datetime.datetime.strptime(date, "%Y-%m-%d")
                other_date = date_fm1.strftime("%d-%m-%Y")
                print(other_date)

            elif option == "2":

                date = input("Enter a date (YYYY-MM-DD): ")

                date_fm1 = datetime.datetime.strptime(date, "%Y-%m-%d")
                other_date = date_fm1.strftime("%B %d, %Y")
                print(other_date)

            elif option == "3":

                date = input("Enter a date(YYYY-MM-DD): ")

                date_fm1 = datetime.datetime.strptime(date, "%Y-%m-%d")
                other_date = date_fm1.strftime("%d %b, %Y (%A)")
                print(other_date)

            else:
                print("Invalid option, Please try again.")

        elif choice == "3":
            print("Go to main menu.")
            break

        else:
            print("Invalid Choice! Please try again.")


def stop_watch():
    start_time = 0
    elapse_time = 0
    running = False

    while True:

        print("1. Start")
        print("2. Stop")
        print("3. Reset")
        print("4. Exit")

        choice = input("Enter a choice: ")

        if choice == "1":
            if not running:
                start_time = time.time()
                running = True
                print("Stopwatch Started: ")

            else:
                print("Stopwatch is already running.")

        elif choice == "2":
            if running:
                elapse_time += time.time() - start_time
                running = False
                print("Stopwatch stopped!")
                print("Elapsed time:", round(elapse_time, 2), "seconds")
            else:
                print("Stopwatch is not running.")

        elif choice == "3":
            start_time = 0
            elapse_time = 0
            running = False

            print("Stopwatch Reset.")

        elif choice == "4":
            print("Exiting the StopWatch....")
            break

        else:
            print("Invalid choice, Please try again.")


def counter():

    seconds = int(input("Enter a number of seconds: "))

    while seconds >= 0:
        print("Time remaining:", seconds, "seconds")
        time.sleep(1)
        seconds -= 1
    print("time's up")


def menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            time_date()
        elif choice == "2":
            differ_betw_two_dates()
        elif choice == "3":
            format_date()
        elif choice == "4":
            stop_watch()
        elif choice == "5":
            counter()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()