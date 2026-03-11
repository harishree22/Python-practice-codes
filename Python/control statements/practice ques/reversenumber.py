def reverse_number(num):
    """Reverse a number"""
    # Handle negative numbers
    is_negative = num < 0
    num = abs(num)
    
    # Reverse by converting to string
    reversed_num = int(str(num)[::-1])
    
    # Apply negative sign if needed
    return -reversed_num if is_negative else reversed_num


# Test cases
print(reverse_number(12345))    # Output: 54321
print(reverse_number(-12345))   # Output: -54321
print(reverse_number(100))      # Output: 1