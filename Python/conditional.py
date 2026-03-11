#conditional statements: used to perform different actions based on different conditions
#types of conditional statements: if statement, if-else statement, if-elif-else
#if statement: used to execute a block of code if a specified condition is true
#if statement syntax
#if condition:
    #block of code to be executed (indentation is important for if statement to work)
#example
age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")

#if-else statement: used to execute a block of code if a specified condition is true, and another block of code if the condition is false
#if-else statement syntax
#if condition:
    #block of code to be executed if condition is true
#else:
    #block of code to be executed if condition is false
#example
age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

#if-elif-else statement: used to execute a block of code if a specified condition is true, and another block of code if the condition is false, and another block of code if the condition is false
#if-elif-else statement syntax
#if condition1:
    #block of code to be executed if condition1 is true
#elif condition2:
    #block of code to be executed if condition2 is true
#else:
    #block of code to be executed if both condition1 and condition2 are false

#example
# age = int(input("Enter your age: "))
if age < 18:
    print("You are a minor.")

elif age >= 18 and age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")

#more examples of all conditional statements
#check if a number is positive, negative or zero
num = int(input("Enter a number: "))
if num<0:
    print("negative")
elif num>0:
    print("positive")
else:
    print("zero")

#find the largest of two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print(f"{num1} is the largest number.")
elif num2 > num1:
    print(f"{num2} is the largest number.")
else:
    print("Both numbers are equal.")