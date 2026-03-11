def fibonacci(n):
    """Generate Fibonacci series of n numbers"""
    fib_series = []
    
    for i in range(n):
        if i == 0:
            fib_series.append(0)
        elif i == 1:
            fib_series.append(1)
        else:
            fib_series.append(fib_series[i-1] + fib_series[i-2])
    
    return fib_series


# Main program
n = int(input("Enter the number of Fibonacci numbers: "))

if n <= 0:
    print("Please enter a positive number")
else:
    result = fibonacci(n)
    print(f"Fibonacci series of {n} numbers:")
    print(result)