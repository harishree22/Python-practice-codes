#encapsulation is the process of hiding the internal details of an object and only exposing the necessary information to the outside world. It is one of the four pillars of object-oriented programming (OOP) and is used to protect the data and methods of an object from unauthorized access and modification.
#In Python, we can achieve encapsulation by using private and protected members. Private members are those that are not accessible outside the class and are defined using double underscores (__). Protected members are those that are accessible within the class and its subclasses and are defined using a single underscore (_).
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance #private attribute that cannot be accessed outside the class
    def deposit(self, amount):
        self.__balance += amount #method to deposit money into the account
    def getbalance(self):
        return self.__balance
acc = BankAccount("bob", 1000)
acc.deposit(500)
print(acc.getbalance())
print(acc.__balance) #this will raise an error because __balance is a private attribute and cannot be accessed outside the class