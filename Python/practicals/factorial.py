num = int(input("Enter a number: "))
factorial = 1
if num < 0:
    print("not defined")
elif num == 0 or num == 1:
    print("factorial = 1")
elif num > 0:
    for i in range(1,num+1):
        factorial*=i
print("Factorial of" ,num, "is", factorial)