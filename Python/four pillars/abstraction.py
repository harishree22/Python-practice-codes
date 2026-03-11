#abstraction is the process pf hiding the internal details of an object and only exposing the necessary information .
class Car:
    def __init__(self):
        self.brake = False
        self.acc = False
        self.clutch = False
    def start(self):
        self.brake = False
        self.acc = True
        self.clutch = True
        print("Car started")
obj= Car()
obj.start()
#explanantion of abstraction


