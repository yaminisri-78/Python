num = (1,3,5,34,45,58,79,90,98,100)

x = 79

i = 0
while i < len(num):
    if(num[i] == x):
        print("Found at index", i)
        break
    else:
        print("Finding..")
    i += 1
