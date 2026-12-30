"""Conditionals. Run this file and pick a program by number."""


def dailyactivityplanner():
    # ================================
    # DAILY ACTIVITY PLANNER
    # ================================

    # ---------- PART 1: homework time ----------
    # YOUR CODE HERE
    # Ask for the homework time in minutes.
    # Turn the answer into a whole number with int().
    hw_time = int(input("hw time in mins"))
    # ---------- PART 2: choose a plan ----------
    # YOUR CODE HERE
    # If the homework time is more than 60, set plan to "start homework now"
    # and print "That is a long homework session."
    # Otherwise, set plan to "finish homework quickly"
    # and print "That is a short homework session."
    if hw_time > 60:
        plan = "start hw now"
        print("Thats a long session")
    else:
        plan = "finish quickly"
        print("Thats very short")
    # ---------- PART 3: free time ----------
    # YOUR CODE HERE
    # Ask: Is there free time after homework? (yes/no)
    # If the answer is "yes", print a reminder to pick a hobby.
    # If the answer is anything else, print nothing.
    ask = input("is there free time aft hw? yes/no ? ").lower()
    if ask == "yes":
        print("Here is a reminder to pick hobby")
    else:
        print("nothing")
    # ---------- PART 4: summary ----------
    print("===== DAILY PLAN =====")
    # YOUR CODE HERE
    # Print the homework minutes, the plan and the free time answer.
    print(hw_time)
    print(plan)
    print("free time yes or no - ",ask)


def homeworkhelper():
    #CODE HERE
    # Ask for the homework time in minutes.
    # Turn the answer into a whole number with int().
    tabodi = int(input("YO man what your homework time in mins"))
    # ---------- PART 2: choose a plan ----------
    # YOUR CODE HERE
    # If the homework time is more than 60, set plan to "start homework now"
    # and print "That is a long homework session."
    # Otherwise, set plan to "finish homework quickly"
    # and print "That is a short homework session."
    if tabodi > 60:
        plan = "Do homework now"
        print("boeing")
    else:
        plan = "im done"
        print("car!")
    # ---------- PART 3: free time ----------
    # YOUR CODE HERE
    # Ask: Is there free time after homework? (yes/no)
    # If the answer is "yes", print a reminder to pick a hobby.
    # If the answer is anything else, print nothing.
    piyo = str(input("you free now?"))
    if piyo == "yes":
        print("hobby")
    else:
        print("airbus")
    # ---------- PART 4: summary ----------
    print("===== DAILY PLAN =====")
    print("Homework minutes:", tabodi)
    print("Plan:", plan)
    print("Free time:", piyo)


def l6():
    print("school day planner")
    print("answer 3 quesions and i will plan your day\n")

    day = input("What day is today?").strip().capitalize()
    weather = input("what is the weather - sunny/rainy/cloudy ").strip().lower()
    work = input("your homework complete? yes|no ").strip().lower()

    #if elif else to clarify day
    if day in ("Saturday", "Sunday"):
        print("Day type is a weekend. Enjoy")

    elif day == "Monday":
        print("day type first day of the week. Plan your week ahead")

    elif day == "Friday":
        print("last school day. plan weekend")

    elif day in ("Tuesday" ,"Wednesday" ,"Thursday"):
        print("regular school day stay focused")

    else:
        print("Invalid")

    #AND operator
    if weather == "sunny" and work == "yes":
        print("Since the homework is completed lets play outside")

    #OR operator
    if weather == "rainy" or weather == "cloudy":
        print("Have an umbrella when you head out")

    #NOT operator
    if not (work == "yes"):
        print("Finish your hw before heading out")

    #combining operastors
    if weather == "rainy" and not (work == "yes"):
        print("Stay home and complete hw")

    elif weather == "sunny" and work == "completed" and not (day in ("Sunday", "Saturday")):
        print("prepare for the school day")

    elif weather == "sunny" and day in ("Saturday", "Sunday"):
        print("have fun in weekend")

    else:
        print("Decide yourself")


def nested_conditional():
    print("Welcome to ride builder")

    choice = int(input("1 for bike 2 for car"))

    if choice == 1:
        bike = int(input("1 for mountain bike 2 for scooter"))
        if bike == 1:
            print("mountains")
        elif bike == 2:
            print("scooters")
        else:
            print("error")
    elif choice == 2:
        car = int(input("1 for Suv 2 for sedan"))
        if car == 1:
            print("family car")
        elif car == 2:
            print("city rider")
        else:
            print("error")
    else:
        print("error")


def swimming():
    print("pool entry chk\n")

    age = int(input("How old are you?"))
    swim = input("Can swim'?")

    if age < 18 and swim == "no":
        print("Get out!")
    elif age > 18 and not swim == "yes":
        print("YOur choice")
    elif age < 12 or swim == "no":
        print("Access denied")

    else:
        print("swim")


PROGRAMS = [
    dailyactivityplanner,
    homeworkhelper,
    l6,
    nested_conditional,
    swimming,
]


for number, program in enumerate(PROGRAMS, start=1):
    print(number, program.__name__.replace("_", " "))
PROGRAMS[int(input("Pick a number: ")) - 1]()
