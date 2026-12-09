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