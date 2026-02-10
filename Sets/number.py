# 1-way
# 9 and 9.0 are treated as same in set so it prints 9 olny as output 
# to print the 2 numbers we need give one number as string

set = {9, 9.0}
print(set)

set = {9, "9.0"}
print(set)

# 2-way
# give set values with respect to their data type

set1 = {
    ("float", 9.0),
    ("int", 9)
}

print(set1)