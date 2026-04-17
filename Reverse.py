word=input("Enter a string: ")
rev=""

for i in range(len(word)-1, -1, -1):
    rev+=str(word[i])

print(str(rev))