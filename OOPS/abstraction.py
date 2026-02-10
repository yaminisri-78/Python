# hiding implementation details of a class and only showing essential features to user

class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.cluth = False

    def start(self):
        self.cluth = True
        self.acc = True # unnessary details and this get hidded by using abstraction
        print("Car Started..")

c1 = Car()
c1.start()