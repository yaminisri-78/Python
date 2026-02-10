list = [10,5,9,4,2,7]

print(list.append(6)) # adds one element at end
print(list) #like string it won't display the updated value if you want to display it after executing you need to write print statement

list.sort() # sorts in ascending order
print(list)

list.sort(reverse=True) # sorts in descending order
print(list)

list.reverse() # reverse list
print(list)

list.insert(3,12) # inserts an element at particular element
print(list)

list.remove(4) # removes first occurence of element
print(list)

list.pop(5) # removes element at index 5
print(list)