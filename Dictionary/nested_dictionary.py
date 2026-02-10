# dictionary inside one dictionary
# representation of dictionary inside another with :

student = {
    "name" : "Yamini",
    "subjects" : {
        "maths" : 97,
        "english" : 94,
        "java" : 85
    }
}

print(student) # to print entire dictionary

print(student["subjects"]) # to print nested dictionary

print(student["subjects"]["java"]) # to print element inside the nested dictionary