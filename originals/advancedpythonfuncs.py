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