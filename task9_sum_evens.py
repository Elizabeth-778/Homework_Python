def sum_even_numbers(start, end):
    """
    Calculate sum of all even numbers from start to end (inclusive).
    Use a loop and if statement.
    """
    # Your code here
    sum_of_even_numbers = 0
    for number in range(start, end + 1):
        if number % 2 == 0:
            sum_of_even_numbers += number
    return sum_of_even_numbers  

if __name__ == "__main__":
    print(sum_even_numbers(1, 10))   # 30 (2+4+6+8+10)
    print(sum_even_numbers(5, 15))   # 60 (6+8+10+12+14) here should be 50