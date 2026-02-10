#  all classes have a function called __init__(), which is always executed when the class is being initiated
# __init__() represents the constructor
# default constructor
def __init__(self):
    pass

# self is mandatory for each and every constructor
# the self parameter is a reference to the current instance of class, and used to access variables that belong to class

# parameterized constructor
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Yamini", 89)
print(s1.name)
print(s1.marks)
        