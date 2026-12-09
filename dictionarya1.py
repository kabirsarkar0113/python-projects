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