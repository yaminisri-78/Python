# class method is bound to class and receives class as an implicit first argument
# note- static method can't access or modify class state and generally for utility

class Student:
    @classmethod # decorator
    def college(self):
        pass

class Person:
    name = "anonymous"

    def changeName(self, name):
        self.__class__.name = "Yamini" # Person.name = name

p1 = Person()
p1.changeName("yamini sri")
print(p1.name)
print(Person.name)