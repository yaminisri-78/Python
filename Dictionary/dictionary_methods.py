student = {
    "name" : "Yamini",
    "subjects" : {
        "maths" : 97,
        "english" : 94,
        "java" : 85
    }
}

#return all keys
print(student.keys()) # to print the no.of key values

print(list(student.keys())) # type conversion converting dictionary to list

print(len(list(student.keys()))) # to find lenth of list and it is the representation of the functuions inside function

#return all values

print(student.values())

print(list(student.values()))

print(len(list(student.values())))

#return keys and values as tuples
print(student.items()) 

# return values according to key value
print(student["name"])
print(student.get("subjects"))

# inserts specified items to dictionary
new = {"name" : "Sri", "age" : 22}
student.update(new)
print(student)