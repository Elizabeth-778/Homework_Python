def count_words_in_file(filename):
    """
    Count total number of words in a file.
    Handle FileNotFoundError - return 0 if file doesn't exist.
    """
    # Your code here
    try:
        with open(filename, "r") as file:
            content = file.read()
            word_count = len(content.split())
            return word_count
    except FileNotFoundError:
        return 0
    
if __name__ == "__main__":
    # If file contains: "Hello world from Python"
    print(count_words_in_file("sample.txt"))  # 4
    print(count_words_in_file("missing.txt")) # 0