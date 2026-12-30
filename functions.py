"""Functions and recursion. Run this file and pick a program by number."""


def artsupplies():
    # PART 1: Define a function with no arguments to greet the customer
    def greet():
        print("Welcome to the art supplies store")

    # PART 2: Call the greet_customer function
    greet()

    # PART 3: Ask for the price per item and the number of items bought
    price_per_item = float(input("Enter the price per art item in dollars: $"))
    items_bought = int(input("Enter the number of art items bought: "))

    # PART 4: Define a function that takes arguments and returns the total cost
    def calculate_total(x,y):
        total = x * y
        return total

    # PART 5: Call calculate_total and store the value it returns
    total_cost = calculate_total(price_per_item, items_bought)

    # PART 6: Use a built-in function to round the total, then print it
    rounded_total = round(total_cost, 2)
    print("Total Cost:", rounded_total)

    # PART 7: Ask how much money the customer paid
    amount_paid = float(input("Enter the amount paid by the customer: "))

    # PART 8: Define a function that takes arguments and returns the change due
    def calculate_change(paid, total):
        change = paid - total
        return change

    # PART 9: Call calculate_change and store the value it returns
    change_due = calculate_change(amount_paid, rounded_total)
    rounded_change = round(change_due, 2)

    # PART 10: Define a function that returns a thank you message based on items bought
    def thank_you_message(items):
        if items >= 5:
            return "Great choice! You picked many art supplies for your project."
        else:
            return "Thanks for shopping at the art supplies store!"

    # PART 11: Call thank_you_message and store the value it returns
    closing_message = thank_you_message(items_bought)

    # PART 12: Print the final art supplies receipt
    print("")
    print("===== ART SUPPLIES BILL =====")
    print("Price Per Item:", price_per_item)
    print("Items Bought:", items_bought)
    print("Total Cost:", rounded_total)
    print("Amount Paid:", amount_paid)
    print("Change Due:", rounded_change)
    print(closing_message)
    print("=============================")


def lemonadestand():
    def greet():
        print("Welcome to the lemonade dispenser")

    greet()

    price_per_cup = float(input("Enter the price per cup"))
    number_of_cups = int(input("Enter the number of cups"))

    def calculate(x,y):
        total_cost = x*y
        return total_cost

    Total_price = calculate(price_per_cup,number_of_cups)
    print("Price_per_cup\n",price_per_cup,"Number_of_cups\n",number_of_cups,"Total price\n",Total_price)


def tipper():
    def calculate(x,y):
        total = x*(1+0.01*y)
        total = round(total,2)
        print(f"Your total amount is {total}")

    bill_amount = float(input("Your bill amount "))
    tip_perc = float(input("tip %"))

    calculate(bill_amount,tip_perc)


def billseating():
    def total(amount,tip):
        total = amount * (1+0.01 * tip)
        total = round(total,2)
        print("pay", total)
        return total

    # PART 2: Call the function with positional arguments
    total(150, 20)


    # PART 3: Define a recursive function with a docstring
    def seating_arrangements(guests):
        '''This is a recursive function to find the number of seating arrangements for guests.'''

        if guests == 0 or guests == 1:
            return 1

        else:
            return guests * seating_arrangements(guests - 1)

    # PART 4: Access and print the docstring
    print(seating_arrangements.__doc__)

    # PART 5: Display seating arrangement results
    print("Seating arrangements for 1 guest:", seating_arrangements(1))
    print("Seating arrangements for 2 guests:", seating_arrangements(2))
    print("Seating arrangements for 3 guests:", seating_arrangements(3))
    print("Seating arrangements for 5 guests:", seating_arrangements(5))


def recursion():
    def factorial(x):
        if x==0 or x==1:
            return 1
        else:
            return x*factorial(x-1)

    print("the factorial of 0 is", factorial(0))
    print("the factorial of 1 is", factorial(1))
    print("the factorial of 2 is", factorial(2))
    print("the factorial of 4 is", factorial(4))
    print("the factorial of 8 is", factorial(8))


def palindrome():
    def palindrome(y):
        lastposition = len(y)-1
        firstposition = 0
        while firstposition<lastposition:
            if y[lastposition] != y[firstposition]:
                return False
            lastposition-=1
            firstposition+=1
        return True
    tuple1 = ("car" , 2332 , "car")
    if palindrome(tuple1):
        print("Tuple is a palindrome")
    else:
        print("tuple isnt a palindrome")

    tuple2 = ("b" , "a" , 2 , 4.2 , 4.2 , 2 ,"a" , "b")
    if palindrome(tuple2):
        print("tuple is a palindrome")
    else:
        print("tuple isnt a palindrome")


def pythontest2():
    print("welcome to calculator")
    def add(x,y):
        answer = x+y
        return answer
    def subtract(x,y):
        answer = x-y
        return answer
    def multiply(x,y):
        answer = x*y
        return answer
    def divide(x,y):
        answer = x/y
        return answer

    try:
        num1 = int(input("enter first number"))
        num2 = int(input("enter second number"))

        operation = input("pick operation- add subtract multiply or divide").lower().strip()

        if operation == "add":
            add = add(num1,num2)
            print("answer is", add)
        elif operation == "subtract":
            add = subtract(num1,num2)
            print("answer is", add)
        elif operation == "multiply":
            add = multiply(num1,num2)
            print("answer is", add)
        elif operation == "divide":
            add = divide(num1,num2)
            print("answer is", add)
    except ZeroDivisionError:
        print("cant divide by zero")
    except ValueError:
        print("use numbers only")


PROGRAMS = [
    artsupplies,
    lemonadestand,
    tipper,
    billseating,
    recursion,
    palindrome,
    pythontest2,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
