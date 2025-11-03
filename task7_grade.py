def get_letter_grade(score):
    """
    Convert score to letter grade.
    A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: below 60
    """
    # Your code here
    letter_to_score_mapping = {
        'A': list(range(90, 101)),
        'B': list(range(80, 90)),
        'C': list(range(70, 80)), 
        'D': list(range(60, 70)),
        'F': list(range(0, 60))
    }

    for letter, grades in letter_to_score_mapping.items():
        if score in grades:
            return letter
    
if __name__ == "__main__":
    print(get_letter_grade(95))  # "A"
    print(get_letter_grade(82))  # "B"
    print(get_letter_grade(55))  # "F"

