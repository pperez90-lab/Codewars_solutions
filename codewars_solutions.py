# Solution: Even or Odd
def even_or_odd(number):
    # Returns "Even" if the number is even, otherwise "Odd"
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


# Solution: Convert a Number to a String
def number_to_string(num):
    # Converts an integer to its string representation
    return str(num)


# Solution: Remove String Spaces
def no_space(x):
    # Removes all spaces from the string x
    return x.replace(" ", "")


# Solution: Vowel Count
def get_count(sentence):
    # Counts the number of vowels in the given string
    vowels = "aeiouAEIOU"
    count = 0
    for char in sentence:
        if char in vowels:
            count += 1
    return count
