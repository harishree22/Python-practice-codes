'''to find maximum numbers from 3 numbers after verifying the input that should be an integer and if user enters a 
string it should run the loop again until the user enters a valid input.'''

while True: #while true is use to create an infinite loop that will run until the user enters a valid input
    num1 = input("Enter first number: ")
    if not num1.isdigit():
        print("Invalid")
        num1 = input("Enter first number: ") #
        
 
    num2 = input("Enter second number: ")
    if not num2.isdigit():
        print("Invalid")
        num2 = input("Enter second number: ")#
    
    num3 = input("Enter third number: ")
    if not num3.isdigit():
        print("Invalid") #if user enters an invalid string the next line will run and ask the user to enter the number again until the user enters a valid input
        num3 = input("Enter third number: ")
    
    num1 = int(num1)
    num2 = int(num2)
    num3 = int(num3)
    if num1 > num2 and num1 > num3:
        print(num1, " is maximum number.")
    elif num2 > num1 and num2 > num3:
        print(num2, "is maximum number.")
    else: 
        print(num3, "is maximum number.")


    