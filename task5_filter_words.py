def filter_long_words(words, min_length):
    """
    Return list of words longer than min_length.
    """
    # Your code here
    longer_than_min_length = []
    for word in words:
        if len(word) > min_length:
            longer_than_min_length.append(word)
    return longer_than_min_length

if __name__ == "__main__":
    words = ["cat", "elephant", "dog", "butterfly"]
    print(filter_long_words(words, 5))  # ["elephant", "butterfly"]