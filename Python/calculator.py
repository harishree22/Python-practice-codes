def add(x,y): return x + y
def subtract(x,y): return x - y
def multiply(x,y):    return x*y
def divide(x,y):  return x/y if y !=0 else "Error! division by zero."
print("simple calculator")
print("select operation: +, -, *, /")
output = input("enter operation:")
a = float(int(input("enter first number:")))
b = float(int(input("enter second number:")))
if output == "+": print("result : ",a + b)
elif output == "-": print("result : ", a-b)
elif output ==  "*": print("result : ", a*b)
elif output == "/": print("result :" , a/b if b !=0 else "Error! division by zero.")
else: print("invalid operation")

