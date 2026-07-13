"""
utils/scientific.py

Scientific Mathematical Functions
"""

import math
from typing import Union

Number = Union[int, float]


# -----------------------------
# Roots
# -----------------------------

def sqrt(x: Number) -> float:
    """Square Root"""
    if x < 0:
        raise ValueError("Square root of a negative number is not supported.")
    return math.sqrt(x)


def cbrt(x: Number) -> float:
    """Cube Root"""
    return math.copysign(abs(x) ** (1 / 3), x)


def nth_root(x: Number, n: Number) -> float:
    """Nth Root"""
    if n == 0:
        raise ValueError("Root cannot be zero.")
    return x ** (1 / n)


# -----------------------------
# Powers
# -----------------------------

def square(x: Number) -> Number:
    return x ** 2


def cube(x: Number) -> Number:
    return x ** 3


def power(x: Number, y: Number) -> Number:
    return x ** y


# -----------------------------
# Basic Functions
# -----------------------------

def factorial(x: Number) -> int:
    if x < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(int(x))


def absolute(x: Number) -> Number:
    return abs(x)


def reciprocal(x: Number) -> float:
    if x == 0:
        raise ValueError("Cannot divide by zero.")
    return 1 / x


def percentage(x: Number) -> float:
    return x / 100


# -----------------------------
# Trigonometry
# -----------------------------

def sin(x: Number) -> float:
    return math.sin(math.radians(x))


def cos(x: Number) -> float:
    return math.cos(math.radians(x))


def tan(x: Number) -> float:
    return math.tan(math.radians(x))


def asin(x: Number) -> float:
    return math.degrees(math.asin(x))


def acos(x: Number) -> float:
    return math.degrees(math.acos(x))


def atan(x: Number) -> float:
    return math.degrees(math.atan(x))


# -----------------------------
# Hyperbolic
# -----------------------------

def sinh(x: Number) -> float:
    return math.sinh(x)


def cosh(x: Number) -> float:
    return math.cosh(x)


def tanh(x: Number) -> float:
    return math.tanh(x)


# -----------------------------
# Logarithms
# -----------------------------

def log10(x: Number) -> float:
    return math.log10(x)


def ln(x: Number) -> float:
    return math.log(x)


def exponential(x: Number) -> float:
    return math.exp(x)


# -----------------------------
# Angle Conversion
# -----------------------------

def radians(x: Number) -> float:
    return math.radians(x)


def degrees(x: Number) -> float:
    return math.degrees(x)


# -----------------------------
# Constants
# -----------------------------

PI = math.pi
E = math.e
TAU = math.tau
INF = math.inf