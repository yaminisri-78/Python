# private attributes & methods are meant to be used only within the class and are not accessible from outside the class
# to represent private  we can use __  before any attribute

class Student:
    __name = "Yamini" # private attr

    def __hello(self): # private function
        print("Hello Person")

# to access the private attributes or methods we have to use one more normal function

    def welcome(self):
        self.__hello()

s1 = Student()

print(s1.welcome())
