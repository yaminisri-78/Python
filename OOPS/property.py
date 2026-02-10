# we use @property decorator on any method in the class to use method as a property

class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property 
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"
    
s1 = Student(89,94,70)
print(s1.percentage)

s1.phy = 80
print(s1.percentage)

# their are many other decorators like @getter and @setter