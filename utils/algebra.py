"""
utils/algebra.py

Symbolic Algebra Utilities
"""

from sympy import (
    symbols,
    sympify,
    simplify,
    expand,
    factor,
    solve,
    diff,
    integrate,
    limit,
    Eq
)


class Algebra:

    @staticmethod
    def simplify_expression(expression: str):

        expr = sympify(expression)

        return simplify(expr)

    @staticmethod
    def expand_expression(expression: str):

        expr = sympify(expression)

        return expand(expr)

    @staticmethod
    def factor_expression(expression: str):

        expr = sympify(expression)

        return factor(expr)

    @staticmethod
    def solve_equation(expression: str):

        x = symbols("x")

        expr = sympify(expression)

        return solve(expr, x)

    @staticmethod
    def differentiate(expression: str):

        x = symbols("x")

        expr = sympify(expression)

        return diff(expr, x)

    @staticmethod
    def integrate(expression: str):

        x = symbols("x")

        expr = sympify(expression)

        return integrate(expr, x)

    @staticmethod
    def calculate_limit(expression: str, value):

        x = symbols("x")

        expr = sympify(expression)

        return limit(expr, x, value)

    @staticmethod
    def substitute(expression: str, variable: str, value):

        expr = sympify(expression)

        var = symbols(variable)

        return expr.subs(var, value)

    @staticmethod
    def evaluate(expression: str):

        expr = sympify(expression)

        return expr.evalf()

    @staticmethod
    def equation(lhs: str, rhs: str):

        return Eq(sympify(lhs), sympify(rhs))