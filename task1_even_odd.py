def check_even_odd(number):
    """
    Check if a number is even or odd.
    Returns: "even" or "odd"
    """
    # Your code here
    if number % 2 == 0:
        return "even"
    else:
        return "odd"
    

    
print(check_even_odd(4))   # "even"
print(check_even_odd(7))   # "odd"


