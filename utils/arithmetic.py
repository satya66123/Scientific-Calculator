"""
utils/arithmetic.py

Basic Arithmetic Operations
"""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Addition"""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Subtraction"""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Multiplication"""
    return a * b


def divide(a: Number, b: Number) -> Number:
    """Division"""

    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


def modulus(a: Number, b: Number) -> Number:
    """Modulus"""

    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a % b


def power(a: Number, b: Number) -> Number:
    """Power"""

    return a ** b


def floor_division(a: Number, b: Number) -> Number:
    """Floor Division"""

    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a // b