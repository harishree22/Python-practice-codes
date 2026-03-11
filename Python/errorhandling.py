#error handling
#to handle errors so that ur code does not stop from executing
#exceptions are errors that occur during the execution of program that disturbs the flow of the program

#syntax:
#try and except
try:
    #code that may give error
    num = int(input("enter a number :"))
    print(10/num)
 #this will handle the error
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("error: please enter a valid value")

#else keyword that runs when there is no error
try:
    file = open('data.txt', 'r')
    content = file.read()
except FileNotFoundError:
    print("file not found")
else:
    print("file opened successfully")
finally:
    print("closing file")
    if 'file' in locals():
        file.close()
#finally keyword that runs always to close the file


#raising the exception
#u use raise keyword to manually raise the exception
age = int(input("enter ur age"))
if age<0:
    raise ValueError('age cannot be negative')
else:
    print('valid age')

#u can create custom exception class by inheriting them
class negativenumbererror(Exception): #this is your custom ecxception for ur type of problem
    pass
number = int(input("enter a positive number: "))
if number<0:
    raise negativenumbererror('number is negative') 
else: 
    print(number)
