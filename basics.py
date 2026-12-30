"""Basics and maths. Run this file and pick a program by number."""


def bitwise_ops():
    x = 4
    y = 2
    print("& - ",x & y)
    print("| -",x | y)
    print("^ -",x ^ y)
    print("~ -",~x)
    print("<< -",x<<1)
    print(">> -",y>>1)


def identity():
    x = 44
    if (type(x) is float):
        print("true")
    else:
        print("false")

    x = 34.4
    if type(x) is not float:
        print("true")
    else:
        print("false")

    y = 12
    z = 12
    if (y is z):
        print("True same identity")

    y = 34
    z = 35
    if (y is not z):
        print("true different identity")
    else:
        print("false same identity")


def precedence():
    a = 23
    b = 44
    c = 98
    d = 11
    x = 0
    x = (a+b)*c/d
    print(f"Value of (a+b)*c/d is {x}")


    name = "Kabir"
    age = 32

    if name == "Alex" or name == "Kabir" and age >= 10:
        print("Welcome")
    else:
        print("Good bye")


def studentmanager():
    # Student App Access Manager

    # Permission values stored as binary bits
    CAMERA = 1       # 0001
    MICROPHONE = 2   # 0010
    STORAGE = 4      # 0100
    LOCATION = 8     # 1000

    # List of apps available to students
    approved_apps = [
        "coding app",
        "math app",
        "reading app",
        "science app"
    ]

    # Get student details
    student_name = input("Enter your name: ")
    requested_app = input("Enter the app you want to access: ").lower()

    print("\n--- Identity Operator Check ---")

    # Use 'is' to check the data type
    if type(student_name) is str:
        print("The student name is stored as text.")

    # Use 'is not' to check the data type
    if type(requested_app) is not int:
        print("The requested app is not stored as a number.")


    print("\n--- Membership Operator Check ---")

    # Use 'in' to check whether the app is approved
    if requested_app in approved_apps:
        print(requested_app, "is an approved student app.")
    else:
        print(requested_app, "is not an approved student app.")

    # Use 'not in' to check restricted apps
    restricted_apps = [
        "gaming app",
        "shopping app",
        "social media app"
    ]

    if requested_app not in restricted_apps:
        print("The app is not in the restricted list.")
    else:
        print("Access denied because the app is restricted.")


    print("\n--- App Permission Settings ---")

    # Combine permissions using the bitwise OR operator
    student_permissions = CAMERA | MICROPHONE | STORAGE

    # Display the permission number in binary
    print("Permission value:", student_permissions)
    print("Permission bits:", bin(student_permissions))

    # Check permissions using the bitwise AND operator
    if student_permissions & CAMERA:
        print("Camera permission: Enabled")

    if student_permissions & MICROPHONE:
        print("Microphone permission: Enabled")

    if student_permissions & STORAGE:
        print("Storage permission: Enabled")

    if student_permissions & LOCATION:
        print("Location permission: Enabled")
    else:
        print("Location permission: Disabled")


    print("\n--- Bit Shift Demonstration ---")

    # Shift the CAMERA bit left to create the next permission value
    next_permission = CAMERA << 1

    print("Camera bit:", bin(CAMERA))
    print("After left shift:", bin(next_permission))

    # Shift the STORAGE bit right
    previous_permission = STORAGE >> 1

    print("Storage bit:", bin(STORAGE))
    print("After right shift:", bin(previous_permission))


    print("\n--- Final Access Result ---")

    # Check both app approval and permission availability
    if requested_app in approved_apps and requested_app not in restricted_apps:
        print("Access granted to", requested_app)
    else:
        print("Access denied to", requested_app)


def divisibility():
    numn = int(input("Enter a numerator: "))
    numd = int(input("Enter a denominator: "))

    if numn%numd == 0:
        print("\n" + str(numn) + " Is divisible by " + str(numd))
    else:
        print("\n" + str(numn) + " Is not divisible by " + str(numd))


def mean():
    mean = 72
    number_vals = 30
    correct_val = 42
    wrong_val = 36
    sum = mean*number_vals
    print("Sum of 30 vals is",sum)
    new_sum = sum -(wrong_val - correct_val)
    print("The new total is",new_sum)
    actual_mean = new_sum/number_vals
    print("The actual mean is",actual_mean)


def mathmodule():
    import math
    print("The ceiling and floor values of 24.96 are:" + str(math.ceil(24.96)) + "and" + str(math.floor(24.96)))
    print(math.ceil(24.96))
    print("The ceiling and floor values of 24.96 are:" , str(math.ceil(24.96)) , "and" , str(math.floor(24.96)))
    # print("The ceiling and floor values of 24.96 are:" + math.ceil(24.96) + "and" + math.floor(24.96))
    print("The ceiling and floor values of 24.96 are:" , math.ceil(24.96) , "and" , math.floor(24.96)) 
    x = 23
    y = -22
    print("the value of x after copying the sign of y is: " , math.copysign(x,y))
    print("the absolute value of y is: " , math.fabs(y))
    print("the gcd value of x and y is" , math.gcd(x,y))


def randomfu():
    # Random Fun Calculator

    # PART 1: Import random and math modules
    import random
    import math

    # PART 2: Generate a random lucky number using randint()
    piyo = random.randint(1,67)
    print(piyo)
    # PART 3: Turn a random number into a random choice
    vehicles = ["car","bus","ariplane"]
    random =   random.choice(vehicles)
    print(random)

    # PART 5: Use math module functions
    decimal_number = float(input("\nEnter a decimal number: "))
    print("cieling and floor", math.ceil(decimal_number) , math.floor(decimal_number))
    # PART 6: Use copysign()
    x = 10
    y = -5
    print("Copy sign result:", math.copysign(x, y))

    # PART 7: Use fabs()
    negative_number = int(input("Enter a negative number: "))
    print("Absolute value:", math.fabs(negative_number))

    # PART 8: Use gcd()
    num1 = int(input("Enter first number for GCD: "))
    num2 = int(input("Enter second number for GCD: "))

    print("GCD is:", math.gcd(num1, num2))


def python_test():
    import random
    secret_num = random.randint(1,50)
    print(secret_num)


def experiment():
    print(0.1+0.2)


PROGRAMS = [
    bitwise_ops,
    identity,
    precedence,
    studentmanager,
    divisibility,
    mean,
    mathmodule,
    randomfu,
    python_test,
    experiment,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
