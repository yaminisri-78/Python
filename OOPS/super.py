# super method is used to access methods of parent class
# calling the parent class constructor in chlid class constructor

class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("Car Started")

    @staticmethod
    def stop():
        print("Car Stopped")

class ToyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type)
        self.name = name
        super().start()

    
c1 = ToyotaCar("Fortuner", "electric")

print(c1.type)