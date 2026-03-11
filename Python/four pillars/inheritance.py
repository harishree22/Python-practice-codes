#inheritance is a fundamental concept in object-oriented programming that allows a new class (called a child class or subclass) to inherit the properties and behaviors of an existing class (called a parent class or superclass). This promotes code reusability and establishes a natural hierarchical relationship between classes.
class employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def info(self):
        print(f'{self.name} earns {self.salary}.')
class manager(employee): #manager is a child class that inherits from the employee class
        def __init__(self, name, salary, team_size):
            super().__init__(name, salary) #super() is used to call the constructor of the parent class
            self.team_size = team_size
        def show_team(self):
                print(f'{self.name} manages a team of {self.team_size} members.')
obj1 = manager("Alice", 80000, 10)
obj1.info()
obj1.show_team()