#methods in oop are functions that are defined inside a class and can be called on an object of that class. They are used to perform operations on the attributes of the class and to define the behavior of the class. Methods can take parameters and can return values. They are defined using the def keyword and are called using the dot notation on an object of the class.

# #class method
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#     @classmethod
#       #class method is a method that is bound to the class and not the instance of the class. It can be called on the class itself and can access the class attributes. It is defined using the @classmethod decorator and takes cls as the first parameter which refers to the class itself.
#       #classmethod decorator is used to define a class method
#     def discount(cls, price, discount_price):
#         discount_amount = price * discount_price /100
#         return cls("Discounted Product", price - discount_amount)
# p1 = Product.discount(1000, 10)
# print(f'Product Name: {p1.name}, Price: {p1.price}')

#static method
class validator:
    @staticmethod
    def valid(email):
        return '@' in email and '.' in email

email = input("Enter your email:")

if validator.valid(email):
    print("Valid email")
else:
    print("Invalid email")

    #static method is a method that is bound to the class and not the instance of the class. It can be called on the class itself and does not have access to the class attributes. It is defined using the @staticmethod decorator and does not take any parameters. It is used to define utility functions that are related to the class but do not need access to the class attributes.



    