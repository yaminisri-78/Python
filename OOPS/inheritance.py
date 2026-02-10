# one class(child) derives properties and methods of another class(parent)

class Car:

    @staticmethod
    def start():
        print("Car Started")

    @staticmethod
    def stop():
        print("Car Stopped")

class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name
    
c1 = ToyotaCar("Fortuner")
c2 = ToyotaCar("Audi")

print(c1.start())
print(c2.start())