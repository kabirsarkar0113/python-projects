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