list = [1,2,3,2,1]
#list = [1,2,3,4,5]

list1 = list.copy()
list1.reverse()

if(list == list1):
    print("Palindrome")
else:
    print("Not Palindrome")