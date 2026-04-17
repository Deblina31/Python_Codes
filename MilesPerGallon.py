from random import randint

gas= randint(10,25)
miles= randint(200, 400)

print("Amount of gas is: "+ str(gas))
print("Amount of miles is: "+ str(miles))
mpg=miles//gas
print("Miles per gallon is: "+ str(mpg))

