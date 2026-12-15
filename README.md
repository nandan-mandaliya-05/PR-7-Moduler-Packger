# PR-7 - Modular Packager

<div align="center">

# 🧰 Multi-Utility Toolkit

### A Python-Based Modular Package and Multi-Utility Application

<img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=700&size=26&duration=3000&pause=1000&color=00C2FF&center=true&vCenter=true&width=850&lines=Multi-Utility+Toolkit;Python+Modules+and+Packages;Date+Time+%7C+Math+%7C+Random+Operations;File+Handling+%7C+UUID+Generation;Modular+Python+Application" alt="Animated Typing Header"/>

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Modular%20Package-00C2FF?style=for-the-badge)
![Application](https://img.shields.io/badge/Application-Console-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

<br>

</div>

---

# 🌟 About The Project

**Multi-Utility Toolkit** is a Python-based modular application designed to perform different everyday operations using separate Python modules.

The application provides a centralized menu that allows users to access multiple utilities, including date and time operations, mathematical calculations, random data generation, unique identifier generation, and file handling.

The project demonstrates practical usage of Python **Modules, Packages, Import Statements, `importlib`, `dir()`, Built-in Libraries, User-Defined Functions, Exception Handling, and File Operations**.

Each utility is organized into an individual Python module inside the `Toolkit` package, making the application easier to maintain, understand, and extend.

It is a learning project designed to strengthen Python programming fundamentals and develop an understanding of modular programming.

> **"Write modular code. Organize functionality. Build reusable Python applications."**

---

# 🎯 Project Objectives

The main objectives of this project are:

- 📦 Understand Python modules and packages.
- 🏗️ Organize code into separate reusable Python files.
- 🔗 Import and use custom modules in a main program.
- 📅 Perform date and time operations.
- 🧮 Perform mathematical calculations.
- 🎲 Generate random numbers and random datasets.
- 🔐 Demonstrate random password and OTP generation.
- 🆔 Generate unique identifiers using UUID.
- 📂 Perform file creation, reading, writing, and appending.
- 🔍 Explore module attributes using `dir()`.
- 🔄 Dynamically import modules using `importlib`.
- 🛡️ Handle invalid inputs using exception handling.
- 🧠 Build a menu-driven modular application.

---

# ✨ Key Features

<table>
<tr>
<td width="50%">

### 📅 Date & Time Operations

Display the current date and time, calculate differences between dates, and convert dates into different formats.

</td>
<td width="50%">

### 🧮 Mathematical Operations

Calculate factorials, compound interest, trigonometric values, geometric areas, and unit conversions.

</td>
</tr>
<tr>
<td width="50%">

### 🎲 Random Data Generation

Generate random numbers, random lists, password demonstrations, OTP demonstrations, and random samples.

</td>
<td width="50%">

### 🆔 UUID Generation

Generate unique UUID4 identifiers and custom invoice IDs.

</td>
</tr>
<tr>
<td width="50%">

### 📂 File Handling

Create new files, write content, read existing files, and append additional content.

</td>
<td width="50%">

### 🔍 Module Exploration

Explore available module attributes using `dir()` and dynamically import modules using `importlib`.

</td>
</tr>
</table>

---

# 🧰 Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,vscode,git,github" alt="Python, VS Code, Git and GitHub"/>

</div>

### Core Technologies

| Technology | Purpose |
|---|---|
| 🐍 Python | Application development |
| 📦 Modules | Organize functionality into separate files |
| 🗂️ Packages | Group related Python modules |
| 🔗 Import Statements | Import custom modules |
| 🔄 `importlib` | Dynamically import modules |
| 🔍 `dir()` | Explore module attributes |
| 📅 `datetime` | Date and time operations |
| ⏱️ `time` | Stopwatch and countdown |
| 🧮 `math` | Mathematical calculations |
| 🎲 `random` | Random data generation |
| 🔤 `string` | Character collections for random strings |
| 🆔 `uuid` | Generate unique identifiers |
| 📂 File Handling | Create, read, write, and append files |
| 🛡️ Exception Handling | Handle invalid input and file errors |
| 🔁 Loops | Repeat menu operations |
| 🔀 Conditional Statements | Handle user choices |
| 🔧 User-Defined Functions | Organize reusable operations |

---

# 🏗️ Project Architecture

The application follows a modular architecture in which each Python file is responsible for a particular category of operations.

### 1. Main Application

The `main.py` file acts as the central entry point of the application.

It imports all utility modules from the `Toolkit` package and provides a main menu to access their functionality.

```python
import importlib

from Toolkit import date_time, mathamtical, random_ops, uuid_ops, file_handle
```

### 2. Custom Package

The `Toolkit` directory contains five individual modules.

Each module contains related functions and its own menu.

### 3. Modular Architecture Diagram

```text
                 Multi-Utility Toolkit
                          |
                          |
                       main.py
                          |
             +------------+------------+
             |            |            |
         Main Menu   Module Imports   Module Explorer
                          |
              +-----------+-----------+
              |           |           |
          Toolkit     Toolkit     Toolkit
              |           |           |
        +-----+-----+-----+-----+-----+
        |     |     |     |     |
     date_time.py   mathamtical.py
        |     |     |     |     |
     random_ops.py  uuid_ops.py
        |
     file_handle.py
```

The main application connects all modules and allows users to access their operations through one interface.

---

# 🔄 Application Workflow

The application starts by importing the required modules and displaying the main menu.

```text
               +----------------------+
               |        START         |
               +----------+-----------+
                          |
               +----------v-----------+
               |    Import Modules   |
               +----------+-----------+
                          |
               +----------v-----------+
               |     Display Menu    |
               +----------+-----------+
                          |
               +----------v-----------+
               |    Enter Choice     |
               +----------+-----------+
                          |
          +---------------+----------------+
          |       |       |       |        |
       Date &   Math   Random   UUID    File
        Time    Ops     Ops     Ops    Handling
          |       |       |       |        |
          +-------+-------+-------+--------+
                          |
               +----------v-----------+
               |   Explore Modules?  |
               +----------+-----------+
                          |
               +----------v-----------+
               |    Continue Menu?   |
               +----------+-----------+
                          |
                     Exit Selected
                          |
               +----------v-----------+
               |         END          |
               +----------------------+
```

---

# 📋 Main Menu Options

When the application starts, it displays the following menu:

```text
==========================
Welcome to Multi-Utility Toolkit
==========================

Choose an option:

1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit

==========================

Enter your choice:
```

The program uses a `while` loop to continuously display the main menu until the user selects option 7.

---

# 📅 1. Date and Time Operations

**Module:** `date_time.py`

This module provides different utilities for working with dates and time using Python's `datetime` and `time` libraries.

### Features

- Display the current date and time.
- Calculate the difference between two dates.
- Format dates into different representations.
- Start, stop, and reset a stopwatch.
- Create a countdown timer.

### A. Display Current Date and Time

The `time_date()` function displays the current date and time.

```python
import datetime

d_t = datetime.datetime.now()

def time_date():
    global d_t
    d_time = d_t.strftime("%Y-%m-%d %I:%M:%S %p")
    print(d_time)
```

**Example Output**

```text
2026-12-16 12:30:00 AM
```

The `strftime()` method converts a datetime object into a formatted string.

### B. Difference Between Two Dates

The `differ_betw_two_dates()` function calculates the difference between two user-provided dates.

```python
date_1 = input("Enter a date 1 (YYYY-MM-DD): ")
date_2 = input("Enter a date 2 (YYYY-MM-DD): ")

d1 = datetime.datetime.strptime(date_1, "%Y-%m-%d")
d2 = datetime.datetime.strptime(date_2, "%Y-%m-%d")

date = d2 - d1

print("Difference:", date.days, "days")
```

**Example Output**

```text
Enter a date 1 (YYYY-MM-DD): 2026-12-01
Enter a date 2 (YYYY-MM-DD): 2026-12-16

Difference: 15 days
```

The `strptime()` method converts a string into a datetime object.

### C. Custom Date Formatting

The `format_date()` function allows users to select different date formats.

Available formats:

| Option | Format | Example |
|---|---|---|
| 1 | DD-MM-YYYY | 16-12-2026 |
| 2 | Month Day, Year | December 16, 2026 |
| 3 | Date with Day | 16 Dec, 2026 (Wednesday) |

**Example**

```python
date = datetime.datetime.strptime("2026-12-16", "%Y-%m-%d")

print(date.strftime("%d-%m-%Y"))
print(date.strftime("%B %d, %Y"))
print(date.strftime("%d %b, %Y (%A)"))
```

### D. Stopwatch

The `stop_watch()` function implements a simple stopwatch.

It supports:

- Start
- Stop
- Reset
- Exit

The program uses `time.time()` to calculate elapsed time.

```python
start_time = 0
elapse_time = 0
running = False

start_time = time.time()
running = True
```

**Example Output**

```text
1. Start
2. Stop
3. Reset
4. Exit

Enter a choice: 1

Stopwatch Started:

Enter a choice: 2

Stopwatch stopped!
Elapsed time: 5.25 seconds
```

### E. Countdown Timer

The `counter()` function takes the number of seconds from the user and counts down to zero.

```python
seconds = int(input("Enter a number of seconds: "))

while seconds >= 0:
    print("Time remaining:", seconds, "seconds")
    time.sleep(1)
    seconds -= 1

print("time's up")
```

**Example Output**

```text
Enter a number of seconds: 3

Time remaining: 3 seconds
Time remaining: 2 seconds
Time remaining: 1 seconds
Time remaining: 0 seconds
time's up
```

### Date and Time Menu

```text
Datetime and Time Operations:

1. Display current date and time
2. Calculate difference between two dates
3. Format date into custom format
4. Stopwatch
5. Countdown Timer
6. Back to Main Menu
```

---

# 🧮 2. Mathematical Operations

**Module:** `mathamtical.py`

This module uses Python's built-in `math` library to perform different mathematical calculations.

### Features

- Calculate factorial.
- Calculate compound interest.
- Perform trigonometric calculations.
- Calculate areas of geometric shapes.
- Convert different units.

### A. Factorial Calculator

The `factorial()` function calculates the factorial of a number using `math.factorial()`.

```python
import math

n = int(input("Enter a number for factorial: "))

print(math.factorial(n))
```

**Example Output**

```text
Enter a number for factorial: 5

The factorial of 5 is: 120
```

Mathematically:

\[
5! = 5 \times 4 \times 3 \times 2 \times 1 = 120
\]

### B. Compound Interest Calculator

The `compound_interest()` function calculates the compound amount using the principal, interest rate, and time.

Formula:

\[
A = P\left(1+\frac{r}{100}\right)^t
\]

Where:

- P = Principal amount
- r = Annual interest rate
- t = Time in years
- A = Final amount

```python
p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest (in %): "))
t = float(input("Enter time (in years): "))

amount = p * (1 + r / 100) ** t

print(f"Compound amount: {amount:.2f}")
```

**Example Output**

```text
Enter principal amount: 10000
Enter rate of interest (in %): 5
Enter time (in years): 2

Compound amount: 11025.00
```

### C. Trigonometric Calculations

The `trigonometry()` function calculates sine, cosine, and tangent values.

```python
degree = float(input("Enter a degree: "))

rad = math.radians(degree)

print("sin:", round(math.sin(rad), 4))
print("cos:", round(math.cos(rad), 4))
print("tan:", round(math.tan(rad), 4))
```

**Example Output**

```text
Enter a degree: 45

sin: 0.7071
cos: 0.7071
tan: 1.0
```

The `math.radians()` function converts degrees into radians because Python's trigonometric functions use radians.

### D. Area of Geometric Shapes

The `area_of_shape()` function calculates the area of four different geometric shapes.

| Shape | Formula |
|---|---|
| Circle | \( \pi r^2 \) |
| Rectangle | \( l \times w \) |
| Square | \( s^2 \) |
| Triangle | \( \frac{1}{2} \times b \times h \) |

**Example: Circle**

```python
radius = float(input("Enter radius of circle: "))

area_circle = math.pi * radius * radius

print(f"Area of circle: {area_circle:.2f}")
```

**Example Output**

```text
Enter radius of circle: 5

Area of circle: 78.54
```

### E. Unit Conversion

The `unit_conversion()` function supports four types of unit conversions.

| Conversion | Formula |
|---|---|
| Kilometers to Miles | km × 0.621371 |
| Celsius to Fahrenheit | (°C × 9/5) + 32 |
| Fahrenheit to Celsius | (°F − 32) × 5/9 |
| Kilograms to Pounds | kg × 2.20462 |

**Example Output**

```text
--- Unit Conversions ---

1. Km to Miles
2. Celsius to Fahrenheit
3. Fahrenheit to Celsius
4. Kg to Pounds (lb)

Enter a choice: 1

Enter km: 10

10.0 km -> 6.21 miles
```

### Mathematical Operations Menu

```text
=== Mathematical Operations ===

1. Calculate Factorial
2. Solve Compound Interest
3. Trigonometric Calculations
4. Area of Geometric Shapes
5. Unit Conversions
6. Back to Main Menu
```

---

# 🎲 3. Random Data Generation

**Module:** `random_ops.py`

This module uses Python's `random` and `string` libraries to generate different types of random data.

### Features

- Generate random numbers.
- Generate random lists.
- Create random password demonstrations.
- Generate six-digit OTP demonstrations.
- Perform random sampling.
- Play a dice game.

### A. Random Number Generation

The `random_number()` function generates a random integer between the minimum and maximum values entered by the user.

```python
import random

low = int(input("Minimum: "))
high = int(input("Maximum: "))

print("Random Number:", random.randint(low, high))
```

**Example Output**

```text
Minimum: 1
Maximum: 100

Random Number: 47
```

### B. Random List Generation

The `random_list()` function generates a list of random integers.

```python
count = int(input("How many numbers: "))

print("Random List:",
      [random.randint(1, 100) for _ in range(count)])
```

**Example Output**

```text
How many numbers: 5

Random List: [12, 67, 34, 89, 45]
```

### C. Random Password Demonstration

The `random_password()` function demonstrates generating a random string using letters, digits, and special characters.

```python
import string

length = int(input("Enter password length: "))

chars = string.ascii_letters + string.digits + "@#$%&!"

password = "".join(
    random.choice(chars) for _ in range(length)
)

print("Generated Password:", password)
```

**Example Output**

```text
Enter password length: 10

Generated Password: A7#kP2@mQ9
```

This is an educational random-string demonstration, not a secure password-generation system.

### D. Random OTP Demonstration

The `random_otp()` function generates a six-digit numeric string.

```python
otp = "".join(
    random.choice(string.digits) for _ in range(6)
)

print("Generated OTP:", otp)
```

**Example Output**

```text
Generated OTP: 482916
```

### E. Random Sampling

The `random_sample()` function selects random names from a predefined list.

```python
names = ["Amit", "Riya", "Karan", "Neha", "Raj", "Pooja"]

k = int(input("Sample size: "))

print("Sample:", random.sample(names, k))
```

**Example Output**

```text
Dataset: ['Amit', 'Riya', 'Karan', 'Neha', 'Raj', 'Pooja']

Sample size: 3

Sample: ['Riya', 'Raj', 'Amit']
```

The `random.sample()` function selects unique elements from the given population.

### F. Dice Game

The `dice_game()` function simulates a simple dice game between the user and the computer.

```python
you = random.randint(1, 6)
computer = random.randint(1, 6)

print("You rolled", you, "- Computer rolled", computer)

if you > computer:
    print("You win!")
elif you < computer:
    print("Computer wins!")
else:
    print("It's a tie!")
```

**Example Output**

```text
You rolled 5 - Computer rolled 3

You win!
```

### Random Operations Menu

```text
Random Data Generation:

1. Generate Random Number
2. Generate Random List
3. Create Random Password
4. Generate Random OTP
5. Random Sampling
6. Dice Game
7. Back to Main Menu
```

---

# 🆔 4. Unique Identifier Generation

**Module:** `uuid_ops.py`

This module uses Python's built-in `uuid` library to generate unique identifiers.

### Features

- Generate UUID version 4.
- Generate custom invoice IDs.

### A. Generate UUID4

The UUID4 function generates a random unique identifier.

```python
import uuid

print("Generated UUID:", uuid.uuid4())
```

**Example Output**

```text
Generated UUID:
550e8400-e29b-41d4-a716-446655440000
```

### B. Generate Invoice ID

The program creates a custom invoice ID using a UUID4 value.

```python
invoice_id = "INV-" + str(uuid.uuid4())[:8].upper()

print("Invoice ID:", invoice_id)
```

**Example Output**

```text
Invoice ID: INV-550E8400
```

### UUID Operations Menu

```text
Generate Unique Identifiers:

1. Generate UUID4
2. Generate Invoice ID
3. Back to Main Menu
```

---

# 📂 5. File Handling Operations

**Module:** `file_handle.py`

This module demonstrates basic file handling operations using Python's built-in file functions.

### Features

- Create a new file.
- Write content into a file.
- Read content from an existing file.
- Append content to a file.

### A. Create a File

The `create_file()` function creates a new file using write mode.

```python
name = input("Enter a file name: ")

open(name, "w").close()

print("File created Successfully.")
```

### B. Write to a File

The `write_file()` function writes user-provided content into a file.

```python
name = input("Enter a file name: ")
data = input("Enter a data to write: ")

with open(name, "w") as f:
    f.write(data)

print("Data written successfully")
```

**Example Output**

```text
Enter a file name: sample.txt
Enter a data to write: Hello Python

Data written successfully
```

### C. Read from a File

The `read_file()` function reads the content of an existing file.

```python
name = input("Enter a file name: ")

with open(name, "r") as f:
    f.seek(0)
    print(f.read())
```

**Example Output**

```text
Enter a file name: sample.txt

Hello Python
```

The program uses `try-except` to handle `FileNotFoundError`.

### D. Append to a File

The `append_file()` function adds new content to the end of an existing file.

```python
name = input("Enter a file name: ")
data = input("Enter a data:")

with open(name, "a") as a:
    a.write(data)
```

**Example Output**

```text
Enter a file name: sample.txt
Enter a data: Welcome to Python

Data appended successfully.
```

### File Operations Menu

```text
File Operations:

1. Create a new file
2. Write to a file
3. Read from a file
4. Append to a file
5. Back to Main Menu
```

---

# 🔍 6. Module Exploration Using `importlib` and `dir()`

The `explore_module()` function demonstrates dynamic module importing and module attribute exploration.

It uses Python's `importlib` library to import a module dynamically.

### Implementation

```python
import importlib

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
```

### Concepts Used

- `importlib.import_module()` dynamically imports a module.
- `dir()` returns the names of attributes available in a module.
- `try-except` handles import errors.
- User input determines which module is explored.

### Example

```text
Enter module name to explore: math

Available Attributes in math module:

['__doc__', '__file__', '__name__', 'acos',
 'asin', 'atan', 'ceil', 'cos', 'degrees',
 'factorial', 'floor', 'pi', 'sin', 'sqrt', ...]
```

This feature demonstrates dynamic importing and introspection in Python.

---

# 🧠 7. Python Concepts Practised

### 📦 Modules

A module is a Python file containing functions, variables, and reusable code.

```python
import datetime
import math
import random
import uuid
```

Used different built-in Python modules to perform specific operations.

### 🗂️ Packages

A package groups related Python modules inside a directory.

```text
Toolkit/
│
├── date_time.py
├── mathamtical.py
├── random_ops.py
├── uuid_ops.py
└── file_handle.py
```

Used a custom package to organize the application.

### 🔗 Import Statements

```python
from Toolkit import date_time, mathamtical, random_ops
```

Imported custom modules into the main application.

### 🔄 Dynamic Importing

```python
module = importlib.import_module(name)
```

Practised importing modules dynamically at runtime.

### 🔍 Module Introspection

```python
print(dir(module))
```

Used `dir()` to explore the attributes and functions available in a module.

### 📅 Date and Time

```python
datetime.datetime.now()
datetime.datetime.strptime(date, "%Y-%m-%d")
datetime.datetime.strftime
```

Practised date formatting, date calculations, and time operations.

### 🧮 Mathematical Functions

```python
math.factorial(5)
math.radians(45)
math.sin(math.radians(45))
math.pi
```

Used mathematical functions and constants.

### 🎲 Random Module

```python
random.randint(1, 100)
random.choice("Python")
random.sample(names, 3)
```

Practised generating random values and selecting random elements.

### 🆔 UUID Module

```python
uuid.uuid4()
```

Generated unique identifiers.

### 📂 File Handling

```python
with open("sample.txt", "r") as file:
    print(file.read())
```

Practised creating, reading, writing, and appending files.

### 🛡️ Exception Handling

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Enter valid numbers!")
```

Handled invalid inputs and file-related errors.

### 🔁 Loops

```python
while True:
    print("Main Menu")
```

Used `while` loops to maintain interactive menus.

### 🔀 Conditional Statements

```python
if choice == "1":
    date_time.menu()

elif choice == "2":
    mathamtical.menu()

else:
    print("Invalid choice!")
```

Handled user selections and application navigation.

### 🔧 User-Defined Functions

```python
def menu():
    while True:
        ...
```

Organized operations into reusable functions.

---

# 📁 Project Structure

```text
PR-7-Moduler-Packger/
│
├── Toolkit/
│   │
│   ├── date_time.py
│   ├── mathamtical.py
│   ├── random_ops.py
│   ├── uuid_ops.py
│   └── file_handle.py
│
├── main.py
│
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main application and menu |
| `date_time.py` | Date and time utilities |
| `mathamtical.py` | Mathematical utilities |
| `random_ops.py` | Random data generation |
| `uuid_ops.py` | Unique identifier generation |
| `file_handle.py` | File handling operations |
| `README.md` | Project documentation |

**Note:** The application uses Python's standard library and does not require external package installation.

---

# 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/nandan-mandaliya-05/PR-7-Moduler-Packger.git
```

### 2. Navigate to the Project Folder

```bash
cd PR-7-Moduler-Packger
```

### 3. Run the Main Python File

```bash
python main.py
```

### Requirements

- Python 3.x
- Terminal or Command Prompt
- Visual Studio Code (optional)
- Git (for cloning the repository)

**Important:** Run `main.py` from the repository's root directory so that the `Toolkit` package can be imported correctly.

---

# 🖥️ Example Application

```text
==========================
Welcome to Multi-Utility Toolkit
==========================

Choose an option:

1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit

==========================

Enter your choice: 2

=== Mathematical Operations ===

1. Calculate Factorial
2. Solve Compound Interest
3. Trigonometric Calculations
4. Area of Geometric Shapes
5. Unit Conversions
6. Back to Main Menu

Enter your choice: 1

Enter a number for factorial: 5

The factorial of 5 is: 120
```

---

# 📈 Project Learning Outcomes

Through this project, I practised:

- 🐍 Python programming fundamentals.
- 📦 Creating and importing Python modules.
- 🗂️ Understanding custom packages.
- 🔗 Importing multiple modules into a main program.
- 🔄 Dynamic module importing using `importlib`.
- 🔍 Exploring module attributes using `dir()`.
- 📅 Date and time manipulation.
- 🧮 Mathematical calculations using the `math` module.
- 🎲 Random data generation.
- 🆔 Unique identifier generation using UUID.
- 📂 File handling operations.
- 🛡️ Exception handling.
- 🔁 Loops and conditional statements.
- 🔧 User-defined functions.
- 🏗️ Modular application architecture.
- 🧠 Organizing code into reusable components.

---

# 🔮 Future Enhancements

The project can be extended with the following features:

- 📅 Add more date and time utilities.
- 🧮 Add additional mathematical calculations.
- 🎲 Support more random data generation options.
- 🔐 Improve password generation using secure random techniques.
- 🆔 Add more custom identifier formats.
- 📂 Add file deletion and file renaming operations.
- 📝 Support reading and writing multiple file formats.
- 🔍 Improve dynamic module exploration.
- 🛡️ Add more input validation.
- 📦 Add a proper package initialization file.
- 🖥️ Develop a graphical user interface.
- 🌐 Convert the toolkit into a web-based application.

---

# 🗺️ Project Roadmap

```text
[████████████████████] 100% Project Structure

[████████████████████] 100% Date and Time Operations

[████████████████████] 100% Mathematical Operations

[████████████████████] 100% Random Data Generation

[████████████████████] 100% UUID Generation

[████████████████████] 100% File Handling

[████████████████████] 100% Main Menu Integration

[████████████████████] 100% Dynamic Module Exploration

[░░░░░░░░░░░░░░░░░░░░]   0% GUI Development

[░░░░░░░░░░░░░░░░░░░░]   0% Advanced Toolkit Features
```

*Roadmap percentages describe the current project stages and can be updated as new features are implemented.*

---

# 🧩 Understanding Modular Programming

Modular programming is a programming approach in which a large application is divided into smaller, independent, and reusable modules.

This project demonstrates how different utilities can be organized into separate Python files and connected through a central main program.

```text
             Main Application
                    |
                    v
             Custom Package
                    |
        +-----------+-----------+
        |           |           |
     Date Time   Mathematics  Random Ops
        |           |           |
        +-----------+-----------+
                    |
             UUID Generation
                    |
             File Handling
                    |
                    v
           Complete Application
```

This approach makes code easier to organize, maintain, reuse, and extend.

---

# ⭐ Why I Built This Project

I created this project to strengthen my understanding of Python modules and packages.

Instead of writing all functionality in a single Python file, I organized different operations into separate modules and integrated them into one application.

The project helped me practise how to:

- Create custom Python modules.
- Organize multiple modules into a package.
- Import and reuse functions.
- Dynamically import modules.
- Explore module attributes.
- Work with Python's built-in libraries.
- Perform mathematical and date/time operations.
- Generate random data and unique identifiers.
- Manage files using Python.
- Develop a menu-driven application.

This project is part of my journey toward learning **Python, Data Science, and AI/ML**.

---

# 👨‍💻 About the Developer

<div align="center">

## Python Developer | Data Science and AI/ML Learner

Currently learning and building projects using:

```text
Python
  ↓
Data Structures
  ↓
Functions and Modules
  ↓
Object-Oriented Programming
  ↓
Data Analysis
  ↓
Data Science
  ↓
AI / ML
```

</div>

---

# 🌐 Connect With Me

<div align="center">

### GitHub

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nandan-mandaliya-05/)

### Project Repository

[![Repository](https://img.shields.io/badge/Project-PR--7--Moduler--Packger-00C2FF?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nandan-mandaliya-05/PR-7-Moduler-Packger)

</div>

---

# ⭐ Support the Project

If you find this project useful or interesting:

- ⭐ **Star** the repository.
- 🍴 **Fork** the repository.
- 💬 **Share** your feedback.
- 🤝 **Connect** with me on GitHub.

Your feedback and suggestions can help improve future versions of this project.

---

<div align="center">

# 🚀 Keep Learning. Keep Building. Keep Growing.

<img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=600&size=22&duration=3500&pause=1000&color=00C2FF&center=true&vCenter=true&width=750&lines=Python+%7C+Modules+%7C+Packages;Build+Projects+%7C+Learn+Concepts+%7C+Grow+Skills;Keep+Learning+%7C+Keep+Building" alt="Animated Footer"/>

<br><br>

**Made with ❤️ and Python by Nandan Mandaliya**

</div>
