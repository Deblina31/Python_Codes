num=int(input("Enter a num: "))
sum=0
print("User entered value is: "+str(num))

while num>0:
    sum+=num
    num-=1

print("Sum is: "+ str(sum))