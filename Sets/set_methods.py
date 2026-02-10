set = {1,2,4,"yamini", "67.90", "sri"}
set1 = {2,5,4,6}

# adding element
set.add("vasa") # adds vasa
print(set)

# removing elements
set.remove(2) # removes 2
print(set)
print(len(set))

# removes/pops random element from the set
set.pop() 
print(set)

# combines both set values & return entire values
print(set.union(set1)) 

#combines only common values & return
print(set.intersection(set1))

# empty the set
set.clear()
print(set)