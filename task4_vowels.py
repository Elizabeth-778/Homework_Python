def count_vowels(text):
    """
    Count the number of vowels (a, e, i, o, u) in text.
    Case-insensitive.
    """
    # Your code here
    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    counter = 0
    for char in text:
        if char in vowels:
            counter += 1
    return counter

if __name__ == "__main__":
    print(count_vowels("Hello World"))  # 3
    print(count_vowels("Python"))       # 1