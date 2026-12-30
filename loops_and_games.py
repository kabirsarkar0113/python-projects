"""Loops, patterns and games. Run this file and pick a program by number."""


def halfpyramid():
    print("Half pyramid pattern of stars: ")
    rows = int(input("Enter the number of rows you want: "))

    for i in range(rows):
        for j in range(i+1):
            print("* ",end="")
        print()


def floyds_triangle():
    print("Floyds triangle pattern: ")
    row = int(input("Enter the number of rows you want: "))
    number = 0

    for i in range(1,row+1):
        for j in range(1,i+1):
            number += 1
            print(number,end="")

        print()


def diamondpattern():
    n = 5  # number of rows in the top half (the widest row is the middle)

    # Top half (including the middle row)
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))

    # Bottom half
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))


def loopartdesigner():
    # Loop Art Designer

    # PART 1: Star pyramid pattern
    print("===== STAR PYRAMID PATTERN =====")

    rows = int(input("Enter number of rows for star pattern: "))

    for i in range(rows):
        for j in range(i + 1):
            print("* ", end="")
        print()


    # PART 2: Floyd's Triangle pattern
    print("===== FLOYD'S TRIANGLE =====")

    rows = int(input("Enter number of rows for Floyd's Triangle: "))
    number = 1

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(number, end=" ")
            number += 1
        print()


    # PART 3: Diamond number pattern
    print("===== DIAMOND NUMBER PATTERN =====")

    row_size = int(input("Enter number of rows for diamond pattern: "))

    if row_size % 2 == 0:
        half_rows = row_size // 2
    else:
        half_rows = row_size // 2 + 1

    space = half_rows - 1

    # Upper half of diamond
    for i in range(1, half_rows + 1):
        for j in range(1, space + 1):
            print(" ", end="")

        space -= 1
        number = 1

        for j in range(2 * i - 1):
            print(number, end="")
            number += 1

        print()

    # Lower half of diamond
    space = 1

    for i in range(1, half_rows):
        for j in range(1, space + 1):
            print(" ", end="")

        space += 1
        number = 1

        for j in range(1, 2 * (half_rows - i)):
            print(number, end="")
            number += 1

        print()


    # PART 4: Final message
    print("===== LOOP ART DESIGN COMPLETE =====")
    print("You created star, triangle, and diamond patterns using nested loops!")


def powercalculator():
    # ================================
    # POWER CALCULATOR
    # ================================

    print("=== Power Calculator ===")

    # ---------- PART 1: ask the two questions ----------
    # YOUR CODE HERE
    # Ask for the base number and store it in  base
    # Ask for the power and store it in  exponent
    # Wrap both in int() — you cannot multiply text.
    base = int(input("base number"))
    exponent = int(input("exponent"))

    # ---------- PART 2: the running total ----------
    # YOUR CODE HERE
    # Create a variable called  result  and start it at 1.
    # Think about why 1 and not 0 before you write it. The hint below explains.
    result = 1

    # ---------- PART 3 + 4: the loop that multiplies ----------
    # YOUR CODE HERE
    # for i in range(1, exponent + 1):
    #     multiply result by base and store it back in result
    #     print which step you are on and what result is now
    for i in range(1, exponent + 1):
        result = result * base
        print("Step", i, ": result =", result)

    # ---------- PART 5: the answer ----------
    # YOUR CODE HERE
    print("\nAnswer:", base, "to the power", exponent, "=", result)


def sum_of_numbers():
    n = int(input("enter the numbers whose sum you want to find - "))
    v = 0

    for i in range(1,n+1):
        v = v + i
        print(i,"sum =", v)


def reversednumbers():
    n = int(input("enter a number: "))
    print("numbers from {0} to {1} are: ".format(1,n))

    for i in range(n,0,-1):
            print(i)
    print("\nthe last value",i)


def reversed_sting():
    word1 = str(input("enter a word to get the reversed string - "))
    word2 = ("")

    for i in word1:
        word2 = i + word2
        print(word2)
    print("\nactual word- ",word1)
    print("reversed word ",word2)


def homeworkcompleter():
    # Homework Completion Tracker

    # PART 1: Set today's total number of homework tasks
    total_homework = 4
    original_count = total_homework
    print(f"You have {original_count} homework tasks to finish today!\n")

    # PART 2: Keep a counter for completed homework and the current task number
    completed_count = 0
    task_num = 1

    # PART 3: Repeat while there are still homework tasks left
    while task_num <= total_homework:

        # PART 4: Work out the current homework task from its number
        if task_num == 1:
            next_task = "Math worksheet"
        elif task_num == 2:
            next_task = "Science reading"
        elif task_num == 3:
            next_task = "English writing"
        else:
            next_task = "Coding practice"

        answer = input(f"Have you finished: {next_task}? (yes/no): ")

        # PART 5: Only move on once the task is marked done
        if answer == "yes":
            completed_count += 1
            task_num += 1
            print("Great job! Homework task completed.")
        else:
            print("Okay, finish it and check again!")

        # PART 6: Print how many homework tasks remain
        print("Homework tasks remaining:", total_homework - completed_count)
        print()

    # PART 7: This only prints once every homework task is marked done
    print("===== ALL HOMEWORK COMPLETE! =====")
    print("Great work finishing your homework today!\n")

    # PART 8: A safe look at what an infinite loop would look like
    print("Now let's safely peek at an infinite loop...")
    test_value = 0
    safety_counter = 0

    while test_value <= 0:
        print("This condition never changes, so this would run forever!")
        safety_counter += 1

        if safety_counter == 3:
            print("(Stopping here on purpose - a real infinite loop never stops on its own!)")
            break

    # PART 9: Print the final homework checklist summary
    print("\n===== HOMEWORK COMPLETION SUMMARY =====")
    print("Homework Assigned Today:", original_count)
    print("Homework Completed:", completed_count)
    print("Homework Remaining:", total_homework - completed_count)
    print("=======================================")


def tasklist():
    total_chores = 4
    original_count = total_chores
    print(f"You have got {total_chores} chores to finish")
    completed_count = 0
    chore_number = 1   

    while chore_number <= total_chores:
        if chore_number == 1:
            next_chore = "make your bed"
        elif chore_number == 2:
            next_chore = "clean the floor"
        elif chore_number == 3:
            next_chore = "feed the pet"
        else:
            next_chore = "wash the dishes"
        answer = input("have you finished: " + next_chore + "yes/no : ")
        if answer == "yes":
            completed_count += 1
            chore_number += 1
            print("great you have finished a chore.chores remaining",)
        else:
            print("finish it and check again")
        print("remaining chores are: ", total_chores - completed_count)

    print("\nthe chores are completed")
    print("\nchore checklist summary")
    print("original_count:",original_count)
    print("completed_count:",completed_count)
    print("remaining_chores:",total_chores - completed_count)


def rockpapersciessors():
    import random

    while True:
        User_actions = (input("input rock paper or scissors ")).lower().strip()
        Possibleactions = ["rock","paper","scissors"]
        computeraction = random.choice(Possibleactions)

        print("user chose",User_actions)
        print("computer chose",computeraction)

        if computeraction == User_actions:
            print("Both chose the same, its a tie!")
        elif computeraction == "scissors" and User_actions == "paper":
            print("Computer wins")
        elif computeraction == "scissors" and User_actions == "rock":
            print("You win!")
        elif computeraction == "paper" and User_actions == "rock":
            print("computer wins!")
        elif computeraction == "paper" and User_actions == "scissors":
                print("You win")
        elif computeraction == "rock" and User_actions == "scissors":
                print("computer win!")
        elif computeraction == "rock" and User_actions == "paper":
                print("You win!")
        play = input("do you want to play again {y|n}")
        if play != "y":
            break


def parkingticket():
    # Parking Ticket Payment Helper

    # PART 1: A function that works out change and sends it back with return
    def calculate_change(paid, price):
        change = paid - price
        return change

    # PART 2: Set the parking ticket price and greet the customer
    ticket_price = 30
    print("===== PARKING TICKET PAYMENT HELPER =====")
    print(f"This parking ticket costs {ticket_price} units.")
    print("Accepted coins: 1, 5, 10, 25\n")

    total_inserted = 0
    coins_inserted = 0

    # PART 3: Keep accepting coins until enough money is inserted
    while True:
        coin = int(input("Insert a coin (1, 5, 10, or 25): "))

        # PART 4: Reject any coin that isn't a valid value
        if coin != 1 and coin != 5 and coin != 10 and coin != 25:
            print("Invalid coin, try again!\n")
            continue

        # PART 5: Add the valid coin to the running total
        total_inserted += coin
        coins_inserted += 1
        print(f"Inserted {coin}. Total so far: {total_inserted}\n")

        # PART 6: Stop asking for coins once enough has been inserted
        if total_inserted >= ticket_price:
            print("Enough money inserted!\n")
            break

    # PART 7: Work out the change using the value returned by calculate_change
    change_due = calculate_change(total_inserted, ticket_price)

    print("Printing your parking ticket...")

    # PART 8: Nothing extra to do when the change is exactly zero
    if change_due == 0:
        pass
    else:
        print(f"Here is your change: {change_due} units")

    # PART 9: Print a short summary of the payment
    print("\n===== PAYMENT SUMMARY =====")
    print("Ticket Price:", ticket_price)
    print("Coins Inserted:", coins_inserted)
    print("Total Paid:", total_inserted)
    print("Change Given:", change_due)
    print("===========================")
    print("Parking ticket payment complete!")


def atmdespenser():
    totalnotes_100 = totalnotes_50 = totalnotes_20 = totalnotes_10 = totalnotes_5 = totalnotes_1 = 0
    customer = 0
    total_dispensed = 0
    serving = True

    while serving:      # outer while loop 1 customer per loop
        name = str(input("name: "))
        amount = int(input(f"Hello, {name} enter the amount you want to withdraw: "))
        if amount <= 0:
            print("invalid amount please enter a positive number")
            continue
        print(f"\nDispensing {amount} units for {name}: ")

        remainingval = amount
        idx = 1
        while idx <= 6:  #this is the inner while loop which breaks the amount into notes
            if idx == 1:
                currency_value = 100
            elif idx == 2:
                currency_value = 50
            elif idx == 3:
                currency_value = 20
            elif idx == 4:
                currency_value = 10
            elif idx == 5:
                currency_value = 5
            else:
                currency_value = 1
            count = remainingval // currency_value
            if count > 0:
                print(f"{count}x{currency_value} - unit notes = {count*currency_value}")
                remainingval = remainingval - count*currency_value
                if currency_value == 100:
                    totalnotes_100 = totalnotes_100 + count
                elif currency_value == 50:
                    totalnotes_50 = totalnotes_50 + count
                elif currency_value == 20:
                    totalnotes_20 = totalnotes_20 + count
                elif currency_value == 10:
                    totalnotes_10 = totalnotes_10 + count
                elif currency_value == 5:
                    totalnotes_5 = totalnotes_5 + count
                else:
                    totalnotes_1 = totalnotes_1 + count
            idx += 1
        customer += 1
        total_dispensed += amount
        print("transaction completed for -",name)
        nextcustomer = input("is there another customer?[yes|no]: ").strip().lower()
        if nextcustomer != "yes":
            serving = False


def billing():
    # ================================
    # GROCERY BILLING QUEUE
    # ================================

    print("=== Grocery Billing Queue ===\n")

    # ---------- PART 1: the five counters ----------
    low_price_items = 0
    medium_price_items = 0
    high_price_items = 0

    customers_served = 0
    total_sales = 0

    billing = True


    # ---------- PART 2: OUTER while — one customer per repeat ----------
    while billing:
        name = input("Enter customer name: ")
        item_count = int(input(f"Hello {name}! How many items are you buying? "))

        # ---------- PART 3: continue on a bad item count ----------
        if item_count <= 0:
            print("Invalid item count. Please enter a positive number.\n")
            continue

        print(f"\nBilling items for {name}:")
        customer_total = 0          # reset for EVERY customer
        item_number = 1

        # ---------- PART 4: INNER while — one item per repeat ----------
        while item_number <= item_count:
            item_name = input("Enter item name: ")
            price = int(input("Enter item price: "))
            quantity = int(input("Enter quantity: "))

            # ---------- PART 5: reject, calculate, band ----------
            if price <= 0 or quantity <= 0:
                print("Invalid price or quantity. Please enter again.\n")
                continue        # does NOT advance item_number — same item is re-asked

            item_total = price * quantity
            print(f"  {item_name}: {quantity} x {price} = {item_total}")

            customer_total += item_total

            if price < 50:
                low_price_items += quantity
            elif price <= 100:
                medium_price_items += quantity
            else:
                high_price_items += quantity

            item_number += 1        # last line of the inner loop

        # ---------- PART 6: finish the customer ----------
        customers_served += 1
        total_sales += customer_total

        print(f"\nTotal bill for {name}: {customer_total}")
        print("Billing complete!\n")

        again = input("Next customer? (yes/no): ")

        if again != "yes":
            billing = False


    # ---------- PART 7: NESTED for report ----------
    print("\n=== Grocery Category Report ===")

    for slot in range(1, 4):                    # outer for — one band per repeat
        if slot == 1:
            label, total = "Low price items", low_price_items
        elif slot == 2:
            label, total = "Medium price items", medium_price_items
        else:
            label, total = "High price items", high_price_items

        if total > 0:
            print(f"  {label}: {total} ", end="")

            for item in range(total):           # inner for — one * per item
                print("*", end="")

            print()

    print(f"\nCustomers served : {customers_served}")
    print(f"Total sales      : {total_sales}")
    print("Grocery billing closed. Goodbye!")


PROGRAMS = [
    halfpyramid,
    floyds_triangle,
    diamondpattern,
    loopartdesigner,
    powercalculator,
    sum_of_numbers,
    reversednumbers,
    reversed_sting,
    homeworkcompleter,
    tasklist,
    rockpapersciessors,
    parkingticket,
    atmdespenser,
    billing,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
