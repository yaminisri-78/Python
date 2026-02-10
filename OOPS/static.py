# static methods that doesn't use self parameter(work at class level)

class Student:
    @staticmethod # decorator
    def college():
        print("XYZ College")

s1 = Student()
print(s1.college)
# decorators allow us to wrap another function in order to extend behaviour of wrapped function, without permanently modifying it
