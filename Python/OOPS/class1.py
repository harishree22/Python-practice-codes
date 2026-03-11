class Dog:
    def __init__(self, name, breed, owner):
        self.name = name 
        self.breed = breed
        self.owner = owner
    def bark(self):
        print("Whoof")
    
class Owner:
    def __init__(self, name, add, phone):
        self.name = name
        self.add = add
        self.phone = phone
    
owner1 = Owner("Alice", "123 Main st","888-999-777")
dog1 = Dog("Tom", "Lab", owner1)
print(dog1.owner.name)
