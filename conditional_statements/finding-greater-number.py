a = int(input("Enter value 1 "))
b = int(input("Enter value 2 "))
c = int(input("Enter value 3 "))

if(a > b and a > c):
    print("first number greater ", a)
elif(b > c):
    print("second number greater ", b)
else:
    print("third number greater ", c)