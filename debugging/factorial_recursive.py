#!/usr/bin/python3
import sys


def factorial(n):
    """
    Function Description:
        Calculates the factorial of a non-negative integer recursively.
        The factorial of n (n!) is the product of all positive integers
        less than or equal to n, with 0! defined as 1.

    Parameters:
        n (int): The non-negative integer for which the factorial is calculated.

    Returns:
        int: The factorial value of n.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


f = factorial(int(sys.argv[1]))
print(f)
