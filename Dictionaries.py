dict ={
    "key1":"value1",
    "key2":"value2",
    "key3":"value3",
    "key4":"value4",
    "key5":"value5"
}

print(dict["key3"])
print ("key7" in dict)
print ("key7" not in dict)

dict2={"Queen": "Bohemian Rhapsody",
        "Bee Gees": "Stayin' Alive",
        "U2": "One",
        "Michael Jackson": "Billie Jean",
        "The Beatles": "Hey Jude",
        "Bob Dylan": "Like A Rolling Stone"}

print(len(dict2))

print(dict2.keys())

for keys in dict2.keys():
    print(keys)

print(dict2.values())

for key, value in dict2.items():
    print(key, value)

if dict2.get("Promise of the Real") == None:
    print("Does not exsists")
else:
    print("Found!")