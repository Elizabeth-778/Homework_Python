def calculate_stats(numbers):
    """
    Calculate min, max, and average from a list of numbers.
    Returns: dictionary with keys 'min', 'max', 'average'
    """
    # Your code here
    min_value = min(numbers)
    max_value = max(numbers)
    average_value = sum(numbers) / len(numbers)
    statistics ={
        "min": min_value,
        "max": max_value,
        "average": average_value
    }
    return statistics

if __name__ == "__main__":
    result = calculate_stats([10, 20, 30, 40, 50])
    print(result)  # {'min': 10, 'max': 50, 'average': 30.0}