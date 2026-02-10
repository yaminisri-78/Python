# loops are used to repeat instructions

count = 1
while count <= 5 :
    print("hello")
    count += 1

# break - used to terminate the loop with respect to condition
# break is a reserved keyword

i = 1
while i <= 5:
    print(i)
    if(i == 3):
        break
    i += 1

print("end of loop")

# continue - used to skip current iteration & continues execution of loop with next iteration

i = 1
while i <= 5:
    if(i == 3):
        i += 1
        continue
    print(i)
    i += 1
