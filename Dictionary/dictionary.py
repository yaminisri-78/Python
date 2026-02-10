# dictionaries are used to store data values in key:value pairs
#they are unordered, mutable(changeable) & don't allow duplicate keys
# representation dictonaryname = { value1, value2, etc}
# we can use anything for a value in dictionary like int, float,string,boolean,list,tuple,etc

# empty dictionary
a = {}
print(type(a))

destails = {
    "name" : "Yamini",
    "age" : 20,
    "cgpa" : 9.02,
    "marks" : [89,76,90,94],
    "subjects" : ["c",78,"java"],
    "topics" : ("dict", "set"),
    "is_adult" : True
}

print(destails) # to print entire dictionary

print(destails["name"])  # to prints seperate values
print(destails["subjects"])

# we add new values and also change already existing values 
destails["surname"] = "Vasa"
print(destails)

destails["name"] = "Sri" #overriding old value with new value
print(destails)