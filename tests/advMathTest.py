"""
tests/test_advanced_math.py
"""

import unittest

from utils.advanced_math import AdvancedMath


class TestAdvancedMath(unittest.TestCase):

    # ----------------------------
    # Equation Solver
    # ----------------------------

    def test_equation_solver(self):

        result = AdvancedMath.solve_equation(

            "x**2-5*x+6"

        )

        self.assertEqual(

            set(result),

            {2,3}

        )

    # ----------------------------
    # Derivative
    # ----------------------------

    def test_derivative(self):

        result = str(

            AdvancedMath.derivative(

                "x**3"

            )

        )

        self.assertEqual(

            result,

            "3*x**2"

        )

    # ----------------------------
    # Integral
    # ----------------------------

    def test_integral(self):

        result = str(

            AdvancedMath.integral(

                "x"

            )

        )

        self.assertEqual(

            result,

            "x**2/2"

        )

    # ----------------------------
    # Simplify
    # ----------------------------

    def test_simplify(self):

        result = str(

            AdvancedMath.simplify(

                "(x+x)"

            )

        )

        self.assertEqual(

            result,

            "2*x"

        )

    # ----------------------------
    # Expand
    # ----------------------------

    def test_expand(self):

        result = str(

            AdvancedMath.expand(

                "(x+1)**2"

            )

        )

        self.assertEqual(

            result,

            "x**2 + 2*x + 1"

        )

    # ----------------------------
    # Factor
    # ----------------------------

    def test_factor(self):

        result = str(

            AdvancedMath.factor(

                "x**2+5*x+6"

            )

        )

        self.assertEqual(

            result,

            "(x + 2)*(x + 3)"

        )

    # ----------------------------
    # Polynomial Roots
    # ----------------------------

    def test_polynomial_roots(self):

        result = AdvancedMath.polynomial_roots(

            "x**2-5*x+6"

        )

        self.assertEqual(

            list(result),

            [2,3]

        )

    # ----------------------------
    # Quadratic
    # ----------------------------

    def test_quadratic(self):

        r1,r2 = AdvancedMath.quadratic(

            1,

            -5,

            6

        )

        roots = {

            round(r1.real),

            round(r2.real)

        }

        self.assertEqual(

            roots,

            {2,3}

        )

    # ----------------------------
    # Complex Addition
    # ----------------------------

    def test_complex_add(self):

        result = AdvancedMath.complex_add(

            1+2j,

            3+4j

        )

        self.assertEqual(

            result,

            4+6j

        )

    # ----------------------------
    # Complex Subtraction
    # ----------------------------

    def test_complex_subtract(self):

        result = AdvancedMath.complex_subtract(

            5+6j,

            1+2j

        )

        self.assertEqual(

            result,

            4+4j

        )

    # ----------------------------
    # Complex Multiplication
    # ----------------------------

    def test_complex_multiply(self):

        result = AdvancedMath.complex_multiply(

            2+3j,

            1+1j

        )

        self.assertEqual(

            result,

            -1+5j

        )

    # ----------------------------
    # Complex Division
    # ----------------------------

    def test_complex_divide(self):

        result = AdvancedMath.complex_divide(

            4+2j,

            1+1j

        )

        self.assertAlmostEqual(

            result.real,

            3,

            places=5

        )

        self.assertAlmostEqual(

            result.imag,

            -1,

            places=5

        )

    # ----------------------------
    # Dot Product
    # ----------------------------

    def test_dot_product(self):

        result = AdvancedMath.dot_product(

            [1,2,3],

            [4,5,6]

        )

        self.assertEqual(

            result,

            32

        )

    # ----------------------------
    # Cross Product
    # ----------------------------

    def test_cross_product(self):

        result = list(

            AdvancedMath.cross_product(

                [1,0,0],

                [0,1,0]

            )

        )

        self.assertEqual(

            result,

            [0,0,1]

        )


if __name__ == "__main__":

    unittest.main(verbosity=2)