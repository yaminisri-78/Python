# attributes are used to access the values

# class.attribute is accessible anywhere in the class
class Student:
    clg_name = "XYZ" # class attr
    name = "anonymous"

#if we have same name for class attribute and object attribute the precedence is high to object attribute

    def __init__(self, name, marks):
        self.name = name # obj attr
        self.marks = marks

s1 = Student("Yamini", 89)
print(s1.name, s1.marks)

print(Student.clg_name)


# obj.attribute is accessible only inside the function