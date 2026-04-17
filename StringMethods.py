mixed_case= "A Song of Ice and Fire"

print(mixed_case.isupper())
print(mixed_case.islower())

print(mixed_case.upper())
print(mixed_case.lower())

title_case=mixed_case.title()
print(title_case)

print(mixed_case.startswith(mixed_case[0]))
print(mixed_case.endswith(mixed_case[len(mixed_case)-1]))

words=mixed_case.split()
print(words)

res="".join(words)
print(res.isalpha())
print(res)