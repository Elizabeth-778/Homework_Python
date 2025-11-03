def find_phone_number(phone_book, name):
    """
    Look up phone number by name.
    Returns phone number or "Not found" if name doesn't exist.
    """
    # Your code here
    return phone_book.get(name, "Not found")

if __name__ == "__main__":
    phones = {"Alice": "123-456", "Bob": "789-012"}
    print(find_phone_number(phones, "Alice"))   # "123-456"
    print(find_phone_number(phones, "Charlie")) # "Not found"