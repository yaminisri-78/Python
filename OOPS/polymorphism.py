# many forms (operator overloading)
# when same operator is allowed to have different meaning according to context

# operators & dunder functions
# a+b  ---   a.__add__(b)
# a-b  ---   a.__sub__(b)
# a*b  ---   a.__mul____(b)
# a/b  ---   a.__truediv____(b)
# a%b  ---   a.__mod____(b)


# adding complex numbers
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def show(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self, num2): # dunder add function
        newReal = self.real+num2.real
        newImg = self.img+num2.img
        return Complex(newReal,newImg)
    
num1 = Complex(1,3)
num1.show()

num2 = Complex(4,6)
num2.show()

num3 = num1.add(num2) # num3 = num1 + num2
num3.show()