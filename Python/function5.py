def func(): #function is a block of code that performs a specific task
    # def is the keyword to define a function
    # for performing a task the function needs to take input parameters that are defined during creation
        print("This is a function.")
func()
#calling the function to execute the code inside the function block and ypu can give values inside the function call for the parameters

def greet(name, age):
        print("Hello",name,"you are",age,"years old.")
greet("Hari",25) #function call with arguments

def add(a,b):
        print('result is:', a+b)
add(6,50) #positional arguments : order of arguments matters

def student(name, age):
        print(f'name: {name}, age: {age}')
student(name= "Ravi", age = 29) #keyword arguments : order of arguments does not matter

def info(name="Harishree", age=63): #default arguments
       print(f'name: {name}, age: {age}')
info()


#return value
def square(num):
        return num * num
result = square(7)
print(result)

#scope of variables
#local variable (created inside a fuction and can be used only inside that function)
y = 20 #global variable
def my_function():
        x = 10 #local variable
        print("local x:",x)
my_function()
print("global y:", y)
#global variable (created outiside a function and can be used anywhere in the code)

count = 1
def increase(x):
        global count
        count += x
increase(x=10)
print(count)

#lambda function (anonymous functions without name)
#used for small tasks
# lambda arguments:expression (syntax)
square = lambda x: x*x #use lambda keyword to create a lambda function
result = square(8)
print(result)