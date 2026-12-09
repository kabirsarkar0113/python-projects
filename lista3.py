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