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