"""
utils/advanced_math.py
"""

import cmath
import numpy as np

from sympy import (
    symbols,
    Eq,
    solve,
    sympify,
    diff,
    integrate,
    expand,
    factor,
    simplify,
    Poly
)

x = symbols("x")


class AdvancedMath:

    @staticmethod
    def solve_equation(expression):

        expr = sympify(expression)

        return solve(Eq(expr, 0), x)

    @staticmethod
    def derivative(expression):

        expr = sympify(expression)

        return diff(expr, x)

    @staticmethod
    def integral(expression):

        expr = sympify(expression)

        return integrate(expr, x)

    @staticmethod
    def simplify(expression):

        return simplify(sympify(expression))

    @staticmethod
    def expand(expression):

        return expand(sympify(expression))

    @staticmethod
    def factor(expression):

        return factor(sympify(expression))

    @staticmethod
    def polynomial_roots(expression):

        expr = Poly(sympify(expression), x)

        return expr.all_roots()

    @staticmethod
    def quadratic(a, b, c):

        d = b**2 - 4*a*c

        r1 = (-b + cmath.sqrt(d)) / (2*a)

        r2 = (-b - cmath.sqrt(d)) / (2*a)

        return r1, r2

    @staticmethod
    def complex_add(a, b):

        return complex(a) + complex(b)

    @staticmethod
    def complex_subtract(a, b):

        return complex(a) - complex(b)

    @staticmethod
    def complex_multiply(a, b):

        return complex(a) * complex(b)

    @staticmethod
    def complex_divide(a, b):

        return complex(a) / complex(b)

    @staticmethod
    def dot_product(v1, v2):

        return np.dot(v1, v2)

    @staticmethod
    def cross_product(v1, v2):

        return np.cross(v1, v2)