# loops are used for sequential traversal
# for traversing list, string, tuples etc

list = [1,2,3,4,5]

for i in list:
    print(i)

###

str = "yamini"

for i in str:
    print(i)

# for with else -- optional

str = "yaminisri"

for i in str:
    if(i == 'i'):
        print("i found")
        break
    print(i)
else:
    print("END")