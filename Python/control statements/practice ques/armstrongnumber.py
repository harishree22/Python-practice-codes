def is_armstrong(num):
    """Check if a number is an Armstrong number"""
    # Convert to string to get number of digits
    digits = str(num)
    num_digits = len(digits)
    
    # Calculate sum of each digit raised to the power of number of digits
    sum_of_powers = sum(int(digit) ** num_digits for digit in digits)
    
    # Check if it equals the original number
    return sum_of_powers == num


# Test cases
test_numbers = [153, 370, 371, 407, 1634, 10]

for num in test_numbers:
    if is_armstrong(num):
        print(f"{num} is an Armstrong number")
    else:
        print(f"{num} is not an Armstrong number")