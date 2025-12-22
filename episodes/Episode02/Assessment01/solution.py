"""
Subtract Two Numbers Program
Student Assignment: Write a function that subtracts two numbers

Instructions:
1. Create a function that takes two parameters: a and b
2. Return the difference: a minus b
3. Make sure the function can be imported and tested
"""


def subtract_numbers(a, b):
    """
    Subtract two numbers and return the result.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The difference a - b
    """
    return a - b


if __name__ == "__main__":
    print(subtract_numbers(10, 5))
    print(subtract_numbers(5, 10))
    print(subtract_numbers(7.5, 2.5))
