"""
Add Two Numbers Program
Student Assignment: Write a function that adds two numbers

Instructions:
1. Create a function that takes two parameters: a and b
2. Return the sum of a and b
3. Make sure the function can be imported and tested
"""


def add_numbers(a, b):
    """
    Add two numbers and return the result.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The sum of a and b
    """
    return a + b


if __name__ == "__main__":
    print(add_numbers(5, 3))
    print(add_numbers(10, -5))
    print(add_numbers(3.5, 2.5))
