# set is mutable but the elements inside the set are immutable
# set is a collection of unordered items
# each element in set must be unique and immutable
# we can store int,float,string,boolean,tuple inside a set but not list and dictionary because they are imutable
# eg. set = {1,2,3,4,5} allowed
# eg2. set1 = {1,2,2,2,2} here repeated elements stored only once so set becomes {1,2}
# empty set representation null_set = set()
# set allows only hashable values

set1 = {1,2,"hello",56.9}

print(set1)
print(type(set1))
print(len(set1))

# empty set
a = set()
print(type(a))