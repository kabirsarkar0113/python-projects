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
