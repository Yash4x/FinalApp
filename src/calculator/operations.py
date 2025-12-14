"""Utility arithmetic operations used by the calculator package.

This module provides simple functions: add, subtract, multiply and divide.
"""


def add(a, b):
    """
    Add two numbers and return the result.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b
    """
    return a + b

def subtract(a, b):
    """
    Subtract b from a and return the result.

    Args:
        a: Number to subtract from
        b: Number to subtract

    Returns:
        The difference (a - b)
    """
    return a - b

def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b

def divide(a, b):
    """
    Divide a by b and return the result.

    Args:
        a: The dividend
        b: The divisor

    Returns:
        The quotient a/b

    Raises:
        ZeroDivisionError: If b is 0
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(a, b):
    """
    Raise a to the power of b.

    Args:
        a: The base
        b: The exponent

    Returns:
        a raised to the power of b (a ** b)
    """
    return a ** b


def modulo(a, b):
    """
    Calculate the modulus (remainder) of a divided by b.

    Args:
        a: The dividend
        b: The divisor

    Returns:
        The remainder of a divided by b (a % b)

    Raises:
        ZeroDivisionError: If b is 0
    """
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulo with zero divisor")
    return a % b
