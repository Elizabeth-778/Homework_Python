def count_word_frequency(words):
    """
    Count frequency of each word in the list.
    Returns: dictionary with word as key and count as value
    """
    # Your code here
    frequency_of_words = {}
    for word in words:
        if word in frequency_of_words:
            frequency_of_words[word] += 1
        else:
            frequency_of_words[word] = 1
    return frequency_of_words

if __name__ == "__main__":
    words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
    print(count_word_frequency(words)) # {"apple": 3, "banana": 2, "cherry": 1}