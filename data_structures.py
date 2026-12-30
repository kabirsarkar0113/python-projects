"""Data structures. Run this file and pick a program by number."""


def lists():
    emptybox = []
    print(emptybox)
    fruits = [ "apple" , "banana" , "cherry"]
    print(fruits)
    print(fruits[::-1])
    print(fruits * 3)

    def matchwords(words):
        count = 0
        lst = []
        for i in words:
            if len(i) > 1 and i[0] == i[-1]:
                count+=1
                lst.append(i)
        print("List of word with the first and last chars same " , lst )
        return count
    Finallst = matchwords(["Anna","lamb","xyz","4354","abda","abc"])
    print("Number of word with first and last letter same are-", Finallst)


def lista3():
    L = [4, 5, 1, 2, 9, 7, 10, 8]
    print("Original List :", L)

    count = 0

    # Finding the sum
    for i in L:
        count += i
        print("the value of i is:",i)
    print(i)

    # divide the total elements by
    # number of elements
    avg = count/len(L)

    print("sum = ", count)
    print("average = ", avg)

    print(L.sort())

    print("Smallest element is:", L[0])

    print("Largest element is:", L[-1])


def markslist():
    # Create an empty list
    empty_list = []
    print(empty_list)

    # PART 1: Create a list of student marks
    marks = [1,2,4,7,3,6,7]
    print(marks)
    # PART 2: Use * operator to repeat a sample marks list
    marks = [1,2,4,7,3,6,7] * 2
    print(marks)
    # PART 3: Find the length of the marks list
    print(len(marks))
    # PART 4: Access items using indexing
    print(marks [2])
    print(marks [-1])
    # PART 5: Access a range using slicing
    print(marks[2:3])
    # PART 6: Reverse the marks list using slicing
    print(marks[::-1])
    # PART 7: Function to find marks that start and end with same digit
    def match_marks(mark_list):
        count = 0
        matched_marks = []

        for mark in mark_list:
            mark_text = str(mark)

            if len(mark_text) > 1 and mark_text[0] == mark_text[-1]:
                count += 1
                matched_marks.append(mark)

        print("Marks with first and last digit same:", matched_marks)
        return count

    same_digit_count = match_marks([88, 72, 99, 65, 77])
    print("Number of matching marks:", same_digit_count)

    # PART 8: Iterate through the list to find sum and average
    total = 0

    for mark in marks:
        total += mark

    average = total / len(marks)

    print("Sum of marks:", total)
    print("Average marks:", average)

    # PART 9: Sort the list to find smallest and largest marks
    marks.sort()

    print("Smallest mark is:", marks[0])
    print("Largest mark is:", marks[-1])

    # PART 10: Print the final student marks summary
    print("")
    print("===== STUDENT MARKS LIST ANALYZER =====")
    print("Sorted Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Lowest Mark:", marks[0])
    print("Highest Mark:", marks[-1])
    print("=======================================")


def tuple():
    # Create a tuple with different data types
    habit_info = ("Reading", True, 7, 20.5)
    print(habit_info)

    # Create a tuple of daily habit completion
    # 1 means completed, 0 means missed
    weekly_habits = (1, 0, 1, 1, 0, 1, 1)
    print(weekly_habits)

    # Find the length of the tuple
    print("Total days tracked:", len(weekly_habits))

    # Access items using indexing
    print("Day 1 status:", weekly_habits[0])
    print("Day 4 status:", weekly_habits[3])

    # Access a range using slicing
    first_three_days = weekly_habits[0:3]
    print("First three days:", first_three_days)

    weekend_days = weekly_habits[5:7]
    print("Weekend days:", weekend_days)

    # Tuples are immutable, so we cannot directly add a new item
    # But we can create a new tuple using the + operator
    weekly_habits = weekly_habits + (1,)
    print("After adding one more day:", weekly_habits)

    # Count completed and missed days
    completed = weekly_habits.count(1)
    missed = weekly_habits.count(0)

    print("Completed days:", completed)
    print("Missed days:", missed)

    # Check each day using indexing
    done = 0
    not_done = 0

    for i in range(0, len(weekly_habits)):
        if weekly_habits[i] == 1:
            done += 1
        else:
            not_done += 1

    if done > not_done:
        print("Great habit progress!")
    else:
        print("Try to be more consistent!")

    # Final habit tracker summary
    print("")
    print("===== WEEKLY HABIT TRACKER =====")
    print("Habit Name:", habit_info[0])
    print("Weekly Record:", weekly_habits)
    print("Completed:", done)
    print("Missed:", not_done)
    print("================================")


def tupleact1():
    tuple = ("a","b","c",22.9,45)
    print(tuple)
    tuple1 = (234,4,4234,4,34,7,67645,23)
    print("len of tuple" , len(tuple1))
    print("tuple.count" , tuple1.count(4))

    tuple2 = tuple1 + (9,5,)
    print(tuple2)
    print("range 3 to 6", tuple1[3:6])
    print("tuple value for 6th pos", tuple1[0])
    print("reversed tuple", tuple[::-1])
    print("ending position", tuple1[:5])
    print("last value", tuple1[-1])


def setsandarrays():
    import array as arr
    basket1 = {"orange","apple","orange","pear"}
    basket2 = {"jackfruit","apple","lemon","grape","lemon"}
    print("the fruits of basket 1",basket1,"\nthe fruits in basket2",basket2)
    commonfruits = basket1.intersection(basket2)
    print("fruits in both baskets",commonfruits)
    fruitcount = arr.array('i',[1,24,45,4,7,4])
    print("the fruitcount in array are",fruitcount)
    fruitcount.insert(2,5)
    print("after inserting values",fruitcount)
    fruitcount.append(10)
    print("after appending values",fruitcount)
    print("the number of times 4 appear in the array",fruitcount.count(4))
    fruitcount.reverse()
    print("the reversed value of fruitcount array",fruitcount)


def snackcounter():
    # PART 1: Create two snack boxes as sets
    snack_box1 = {"chips", "juice", "cookies", "chips", "apple"}
    snack_box2 = {"cookies", "sandwich", "juice", "sandwich"}
    print("Snack Box 1:", snack_box1)
    print("Snack Box 2:", snack_box2)

    # PART 2: Add a new snack to snack_box1
    snack_box1.add("banana")
    print("Snack Box 1 after adding banana:", snack_box1)

    # PART 3: Find snacks common to both boxes
    common_snacks = snack_box1.intersection(snack_box2)
    print("Snacks in both boxes:", common_snacks)

    # PART 4: Create an array of snack counts using the array module
    import array as arr
    snack_counts = arr.array('i', [4, 6, 3, 5])
    print("Snack counts array:", snack_counts)

    # PART 5: Add new snack counts to the array
    snack_counts.insert(0, 2)
    snack_counts.append(7)
    print("Snack counts after adding items:", snack_counts)

    # PART 6: Count how many times the number 5 appears in the array
    count_of_5 = snack_counts.count(5)
    print("Number of times 5 appears:", count_of_5)

    # PART 7: Reverse the order of the snack counts array
    snack_counts.reverse()
    print("Reversed snack counts array:", snack_counts)

    # PART 8: Print the final school snack counter summary
    print("")
    print("===== SCHOOL SNACK COUNTER =====")
    print("Snack Box 1:", snack_box1)
    print("Snack Box 2:", snack_box2)
    print("Shared snacks:", common_snacks)
    print("Snack counts:", snack_counts)
    print("================================")


def dictionarya1():
    student_details = {"id1":{"name":"sam","grade":5,"subject":"English"},"id2":{"name":"bill","grade":5,"subject":"maths"},"id3":{"name":"bob","grade":5,"subject":"Science"},"id4":{"name":"sam","grade":5,"subject":"English"},"id5":{"name":"sam","grade":5,"subject":"History"}}
    newdictionary = {}
    namelist = []
    for j,i in student_details.items():
        newdetail = (i.get("name"),i.get("grade"),i.get("subject"))
        print(j)
        if newdetail not in namelist:
            namelist.append(newdetail)
            newdictionary[j] = i
    print("the dictionary is:",newdictionary,)      
    print("the list is:",namelist)  
    print("the original dictionary was:",student_details)
    print("newdetail:",newdetail)


def studentrecordcleaner():
    # PART 1: Create a dictionary of student records
    student_data = {
        "id1": {"name": "Sara", "class": "V", "subject": "english, math, science"},
        "id2": {"name": "David", "class": "V", "subject": "english, math, science"},
        "id3": {"name": "Sara", "class": "V", "subject": "english, math, science"},
        "id4": {"name": "Surya", "class": "V", "subject": "english, coding, math"}
    }

    print("Original Student Records:")
    print(student_data)

    # PART 2: Access values from the dictionary
    print("")
    print("Details of id1:")
    print(student_data.get("id1", "Not Found"))

    print("")
    print("Details of id5:")
    print(student_data.get("id5", "Not Found"))

    # PART 3: Add a new student record
    student_data["id5"] = {
        "name": "Anaya",
        "class": "V",
        "subject": "english, art, science"
    }

    print("")
    print("After adding id5:")
    print(student_data)

    # PART 4: Update an existing student record
    student_data["id2"]["subject"] = "english, math, coding"

    print("")
    print("After updating id2 subject:")
    print(student_data["id2"])

    # PART 5: Remove duplicate student records
    cleaned_data = {}
    seen_records = []

    for student_id, details in student_data.items():
        unique_key = (details["name"], details["class"], details["subject"])

        if unique_key not in seen_records:
            seen_records.append(unique_key)
            cleaned_data[student_id] = details

    student_data = cleaned_data

    print("")
    print("After removing duplicate records:")
    print(student_data)

    # PART 6: Remove one student record using pop()
    removed_student = student_data.pop("id4", "Student not found")

    print("")
    print("Removed student:")
    print(removed_student)

    # PART 7: Check the dictionary's length
    print("")
    print("Total student records left:", len(student_data))

    # PART 8: Iterate through the dictionary
    print("")
    print("===== FINAL STUDENT SUBJECT RECORDS =====")

    for student_id, details in student_data.items():
        print(student_id, ":", details)

    print("==========================================")


def studentgradebook():
    gradebook = {"pogo": 44, "chrissy": 39, "alice": 74, "rachel": 43, "sam": 33}

    total = 0
    for score in gradebook.values():
        total = total + score
    average = total / len(gradebook)
    print( average)

    top = max(gradebook, key=gradebook.get)
    bottom = min(gradebook, key=gradebook.get)
    print("best", top, gradebook[top])
    print("worst", bottom, gradebook[bottom])

    name = input("What student do you want to look up? ").lower()
    score = gradebook.get(name)
    print(name,score)


def advancedpythonfuncs():
    store_items = ["apple","bananna","bread","mango","cucumber"]
    stock_count = [2,3,4,0,2]
    inventory = {item:count for item,count in zip(store_items,stock_count)}
    print("full inventory,",inventory)

    available_stock = [item for item in store_items if inventory[item]>0]
    print("available stock",available_stock)

    chosen_item = input("what item do you want?")
    if chosen_item not in inventory or inventory[chosen_item]==0:
        print("chosen item is out of stock")
        exit()

    prices = [12,34,44,54,79]
    markup = int(input("Enter the markup amount to be added to every price"))
    markup_prices = list(map(lambda p:p + markup,prices))
    print("the markup prices of items are",markup_prices)

    item = store_items.index(chosen_item)
    chosen_price = markup_prices[item]
    print(F"price of your chosen item {chosen_item} after markup is {chosen_price}")

    inventory[chosen_item] -=1
    print(f"{chosen_item} is purchased. Remaining stock {inventory[chosen_item]}")


def advancedpytonfunc():
    #part 1
    items = ["pencil","eraser","sharpener","color pencil"]
    numbers = [5,35,37,76]
    #part 2
    inventory = {item: count for item, count in zip(items, numbers)}
    print("full inventory",inventory)
    #part 3
    in_stock_items = [item for item in items if inventory[item] > 0]
    print('in stock items',in_stock_items)
    #part4
    choosenitem = input("which item would you like?")
    #part5
    if choosenitem not in inventory or inventory[choosenitem] == 0:
        print("chosen item is out of stock stooping the checker")
        exit()
    #part6
    prices = [10,34,89,25,73]
    markup = int(input("enter the markup price you would like to the prices? "))

    markup_price = list(map(lambda p: p + markup, prices))
    print(markup_price)

    itemindex = items.index(choosenitem)
    chosen_price = markup_price[itemindex]
    print("price of",choosenitem, "aftermarkup", chosen_price)

    inventory[choosenitem] = inventory[choosenitem] - 1
    print(choosenitem, "remainingstock",inventory[choosenitem])


def f():
    # PART 1: Create the library's book names and available copy counts
    books = ["matilda", "harry potter", "wonder", "the jungle book", "charlie"]
    copy_counts = [4, 0, 6, 3, 2]

    # PART 2: Pair books with copy counts into a dictionary
    library = {book: count for book, count in zip(books, copy_counts)}
    print("Full Library Stock:", library)

    # PART 3: Filter only the books that are available
    available_books = [book for book in books if library[book] > 0]
    print("Books Available:", available_books)

    # PART 4: Ask the reader which book they want to borrow
    chosen_book = input("Which book do you want to borrow? ")

    # PART 5: Stop the checker early if the chosen book is not available
    if chosen_book not in library or library[chosen_book] == 0:
        print(chosen_book, "is not available! Stopping the checker.")
        exit()

    # PART 6: Create late fees and ask for an extra fee amount
    late_fees = [5, 8, 4, 6, 7]
    extra_fee = int(input("Enter the extra library fee to add to every book: "))

    # PART 7: Apply the extra fee to every late fee using map()
    updated_fees = list(map(lambda fee: fee + extra_fee, late_fees))
    print("Updated Late Fees:", updated_fees)

    # PART 8: Find the updated fee of the chosen book
    book_index = books.index(chosen_book)
    chosen_fee = updated_fees[book_index]
    print("Late fee for", chosen_book, "after update:", chosen_fee)

    # PART 9: Reduce the copy count after borrowing
    library[chosen_book] = library[chosen_book] - 1
    print(chosen_book, "borrowed! Remaining copies:", library[chosen_book])

    # PART 10: Print the final library summary
    print("")
    print("===== LIBRARY BOOK AVAILABILITY CHECKER =====")
    print("Book Borrowed:", chosen_book)
    print("Late Fee:", chosen_fee)
    print("Updated Library Stock:", library)
    print("=============================================")


PROGRAMS = [
    lists,
    lista3,
    markslist,
    tuple,
    tupleact1,
    setsandarrays,
    snackcounter,
    dictionarya1,
    studentrecordcleaner,
    studentgradebook,
    advancedpythonfuncs,
    advancedpytonfunc,
    f,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
