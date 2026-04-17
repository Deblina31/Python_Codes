celsius= float(input("Enter temperature in celsius: "))

def fahrenheit(celsius):
    f=1.8*celsius+32
    return round(f,1)

print ("The Fahrenheit equivalent of "+ str(celsius)+" degrees Celsius is: " + str(fahrenheit(celsius)))

