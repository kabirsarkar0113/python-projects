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