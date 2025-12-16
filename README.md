# Codewars Python Solutions

This repository contains my Python solutions for four introductory Codewars katas. Each solution is implemented as a function inside a single file named `codewars_solutions.py`, with clear comments separating each challenge.

## Repository

GitHub repository (public for grading):  
https://github.com/pperez90-lab/Codewars_solutions.git

## File Structure

- `codewars_solutions.py`
  - `even_or_odd(number)`
  - `number_to_string(num)`
  - `no_space(x)`
  - `get_count(sentence)`

## Kata Descriptions

- **Even or Odd**  
  Create a function that takes an integer and returns `"Even"` for even numbers or `"Odd"` for odd numbers.

- **Convert a Number to a String**  
  Implement a function that transforms an integer into its string representation.

- **Remove String Spaces**  
  Write a function that removes all spaces from a string and returns the resulting string.

- **Vowel Count**  
  Return the number of vowels (`a, e, i, o, u`) in a given string of lowercase letters and spaces.

## How to Run

1. Clone the repository and navigate into the project folder:

- git clone https://github.com/pperez90-lab/Codewars_solutions.git
- cd Codewars_solutions

2. Open a Python shell or another script in the same directory and import the functions:

from codewars_solutions import (
even_or_odd,
number_to_string,
no_space,
get_count,
)

print(even_or_odd(4)) # "Even"
print(number_to_string(123)) # "123"
print(no_space("8 j 8 mBliB8g")) # "8j8mBliB8g"
print(get_count("hello world")) # 3

## Notes

- All solutions are written in Python 3 and use only the standard library.

- Each function was verified to pass the corresponding Codewars test cases before being added to this file.
