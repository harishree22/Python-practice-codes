#polymorphism is the ability of an object to take on many forms. It allows us to use a single interface to represent different types of objects. In Python, polymorphism is achieved through method overriding and method overloading.
class animal:
    def sound(self):
        pass
class dog(animal):
    def sound(self):
        return "Bark"
class cat(animal):
    def sound(self):
        return "Meow"
a1 = [dog(), cat()]
for a in a1:
    print(a.sound())