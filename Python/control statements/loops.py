#control statements: that control the flow of execution of a program
#loops that execute a block of code repeatedly until a certain condition is met
#types of loops: for loop, while loop
#for loop:used to iterate over a sequence  
#for loop syntax
#for var in sequence:
    #block of code to be executed (indentation is important for loop to work)

# #example
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

for i in range(5): #range is a built-in-function that generate a sequence of numbers
    print(i)

for i in range(1, 10, 2): #this will generate a sequence of numbers from 1 to 9 with a step of 2
    print(i)

# #print all even numbers between 1 and 50
for i in range(1,51):
    if i % 2 == 0:
        print(i)


# #odd numbers
for i in range(1,51):
    if i % 2 != 0:
        print(i)



# #table of a given number
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num*i)



# #sum of first n natural numbers
n = int(input("Enter a number: "))
sum = 0
for i in range(1, n+1):
    sum+=i
    print(i,"=", sum)



# #square of numbers from 1 to 10

for i in range(1,11):
    print(i,"=", i**2)


#count how many numbers are divisible by 3 between 1 and 100
count = 0
for i in range(1,101):
    if i % 3 == 0:
        count = count +1
print(count)




