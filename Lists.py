list1=[31,56.3,False,"Deblina",[1,2,3]]
list2=list("Mango")

print(list1)
print(list2)
print('e' in list2)
print('a' not in list2)

list3=[[0, 2], [4, 6], [8, 10], [12, 14]]
print(list3[3][1])

list4=  ["chair", "table", "desk", "lamp", "bed"]
print(list4[-5])

print("Most people own at least " + str(list3[0][1]) +" "+ list4[0]+"s.")

list5=[0.98, 8.76, 6.54, 4.32]

print(list5[1:])
print(list5[1:3])
print(list5[0:2])

arctic_animals= ["penguin", "elephant", "polar bear", "walrus", "tiger", "reindeer"]

del arctic_animals[4]
arctic_animals.remove("elephant")
arctic_animals.append("arctic fox")
arctic_animals.insert(2,"snowy owl")
arctic_animals.sort()

print(arctic_animals)
print(arctic_animals.index("reindeer"))
print(arctic_animals.pop())
