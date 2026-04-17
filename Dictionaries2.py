# dict={}.fromkeys("bcdfghjklmnpqrstvwxyz", "consonant")

# for key, value in dict.items():
#     print(key, value)


# fast_food_items = {"McDonald's": "Big Mac",
#                     "Burger King": "Whopper",
#                     "Chick-fil-A": "Original Chicken Sandwich"}

# print(fast_food_items.pop("McDonald's"))

# fast_food_items.popitem()
# print(fast_food_items)

internet_celebrities = {"DrDisrespect": "YouTube",
                         "ZLaner": "Facebook",
                        "Ninja": "Mixer"}

another_one = {"shroud": "Twitch"}

internet_celebrities.update(another_one)
internet_celebrities_copy=internet_celebrities
internet_celebrities.clear()

print(internet_celebrities)
print(internet_celebrities_copy)