def is_palindrome(s):
    """
    Check if a string is a palindrome.
    Ignores spaces and case sensitivity.
    """
    # Remove spaces and convert to lowercase
    cleaned = s.replace(" ", "").lower()
    
    # Compare string with its reverse
    return cleaned == cleaned[::-1]


# Test cases
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("A man a plan a canal Panama"))  # True