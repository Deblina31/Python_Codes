def volume(l,w,h):
    v=l*w*h
    return v


length=int(input("Enter length of prism: "))
width= int(input("Enter width of prism: "))
height= int(input("Enter height of prism: "))

print("The volume of the rectangular prism is "+str(volume(length, width, height))+" cubic feet.")