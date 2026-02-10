# similar to string slicing
# syntax: [start_index : end_index]

marks = [89,97,70,83,69]
print(marks[1:4])
print(marks[:4]) #marks[0:4]
print(marks[1:]) # marks[1:len(marks)]

# negative indexing 
print(marks[-3:-1])