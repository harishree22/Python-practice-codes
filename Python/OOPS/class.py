#Object Oriented Programming (OOP) in Python
#OOP is a programming paradigm that uses objects and classes to organize code. It allows us to create reusable and modular code.
#class is the blueprint for Creating objects.
#object is an instance of a class. It is a real-world entity that has attributes and behaviors.
class Student:
    pass #this is an empty class that does not have any attributes or methods
s1 = Student() #creating an object of the class Student
print(s1) #this will print the memory address of the object s1

class Student_Info:
    def __init__(self, name, age, grade): #this is a constructor that initializes the attributes of the class
        self.name = name #self is a reference to the current instance of the class
        self.age = age
        self.grade = grade
    def study(self, subject):
        print(f'{self.name} is studying {subject}')
s2 = Student_Info("Alice", 20, "A") #creating an object of the class StudentInfo and passing values to the constructor
print(s2.name) #this will print the name of the student
print(s2.age) #this will print the age of the student
print(s2.grade) #this will print the grade of the student
print(s2.study("Math"))

    #what is a constructor? it is a special method that is called when an object is created. It is used to initialize the attributes of the class.
    #what is self? it is a reference to the current instance of the class. It is used to access the attributes and methods of the class.

  

