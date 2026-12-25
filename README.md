# Python Projects

A collection of my Python practice programs, from single-line experiments to small interactive tools such as an ATM note dispenser, a grocery billing queue and a number guessing game.

## Getting started

You need Python 3. Almost every script uses only the standard library.

```bash
git clone https://github.com/kabirsarkar0113/python-projects.git
cd python-projects
python3 atmdespenser.py
```

Put quotes around file names that contain spaces:

```bash
python3 "floyds triangle.py"
```

On Windows, use `python` instead of `python3`.

The exception is `p.py`, which needs two extra packages and downloads a language model the first time it runs:

```bash
pip install transformers torch
```

## What's inside

### Basics, operators and maths

| File | What it does |
|---|---|
| `Bitwise ops.py` | Bitwise operators |
| `identity.py` | `is` and `is not` |
| `precedence.py` | Operator precedence |
| `studentmanager.py` | App access checker using membership, identity and bit operators |
| `Divisibility.py` | Checks whether one number divides another |
| `mean.py` | Corrects a mean after a wrongly recorded value |
| `mathmodule.py` | Functions from the `math` module |
| `randomfu.py` | Random numbers and `math` functions |
| `Python test.py` | Prints a random number |
| `experiment.py` | Floating-point addition (`0.1 + 0.2`) |

### Conditionals

| File | What it does |
|---|---|
| `Dailyactivityplanner.py` | Plans homework and free time |
| `homeworkhelper.py` | A casual take on the planner |
| `l6.py` | School day planner using `and`, `or`, `not` |
| `library.py` | Fiction or non-fiction menu |
| `membership.py` | Grades an average mark using `range` |
| `nested conditional.py` | Choose a bike or car |
| `swimming.py` | Pool entry check |
| `grocerycomparison.py` | Compares grocery costs |

### Loops, patterns and games

| File | What it does |
|---|---|
| `Halfpyramid.py` | Half pyramid of stars |
| `floyds triangle.py` | Floyd's triangle |
| `diamond pattern.py`, `diamondpattern.py` | Diamond of stars (identical copies) |
| `loopartdesigner.py` | Star, number and diamond patterns |
| `loops.py`, `powercalculator.py` | Power calculator |
| `sum of numbers.py` | Running total from 1 to n |
| `reversednumbers.py` | Counts down from n |
| `reversed sting.py` | Reverses a word |
| `homeworkcompleter.py` | Homework checklist |
| `tasklist.py` | Chore checklist |
| `numberguess.py`, `numbergs.py` | Number guessing game |
| `rockpapersciessors.py` | Rock, paper, scissors against the computer |
| `parkingticket.py` | Pays for a parking ticket with coins |
| `keywords.py` | Vending machine that accepts coins |
| `atmdespenser.py` | Splits a withdrawal into notes |
| `billing.py` | Grocery billing queue with a category report |

### Functions and recursion

| File | What it does |
|---|---|
| `artsupplies.py` | Art supplies receipt |
| `lemonade stand.py`, `lemonadestand.py` | Lemonade order total |
| `lemonade.py` | Function calls experiment |
| `tipper.py` | Tip calculator |
| `billseating.py` | Bill with tip, and seating arrangements by recursion |
| `recursion.py` | Factorials by recursion |
| `palindrome.py` | Checks whether a tuple is a palindrome |
| `pythontest2.py` | Four-operation calculator |

### Data structures

| File | What it does |
|---|---|
| `lists.py`, `lista3.py`, `markslist.py` | List operations |
| `tuple.py`, `tupleact1.py` | Tuple operations and a habit tracker |
| `setsandarrays.py`, `snackcounter.py` | Sets and arrays |
| `dictionarya1.py`, `studentrecordcleaner.py` | Removing duplicate records from dictionaries |
| `studentgradebook.py` | Average, best and worst marks |
| `advancedpythonfuncs.py`, `advancedpytonfunc.py` | Store inventory using comprehensions, `zip` and `map` |
| `f.py` | Library book availability checker |

### Classes

| File | What it does |
|---|---|
| `bus.py` | Inheritance with vehicles and cars |
| `petprofile.py` | Classes, objects and attributes |

### Error handling

| File | What it does |
|---|---|
| `exeptiona1.py`, `exeptiona2.py`, `exeptiona3.py` | `try` and `except` exercises |
| `shopping.py` | Discount calculator that asks again after bad input |

### Other and unfinished

| File | What it does |
|---|---|
| `p.py` | Asks a small language model to explain gravity |
| `massagecompany.py` | Massage payment calculator (unfinished) |
| `main copy.py` | Harvest earnings calculator (currently broken) |
| `Grocery.py` | Empty |

## Known issues

- [ ] `numberguess.py`, `numbergs.py`: missing `:` after the `while` condition, and the guess is not saved
- [ ] `main copy.py`: two lines are jumbled, causing a syntax error
- [ ] `massagecompany.py`: crashes on the payment line
- [ ] `membership.py`: some boundary marks get the wrong grade, such as 90 and 100
- [ ] `library.py`: `fic == 1 or 2` is always true
- [ ] `grocerycomparison.py`: missing parentheses give the wrong cost per person
- [ ] `lemonade.py`: prints nothing because `greet()` is never called from outside
