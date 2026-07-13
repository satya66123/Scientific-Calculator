"""
tests/test_number_theory.py
"""

import unittest

from utils.number_theory import NumberTheory


class TestNumberTheory(unittest.TestCase):

    # ----------------------------
    # Prime
    # ----------------------------

    def test_is_prime_true(self):
        self.assertTrue(
            NumberTheory.is_prime(17)
        )

    def test_is_prime_false(self):
        self.assertFalse(
            NumberTheory.is_prime(15)
        )

    def test_is_prime_one(self):
        self.assertFalse(
            NumberTheory.is_prime(1)
        )

    def test_is_prime_zero(self):
        self.assertFalse(
            NumberTheory.is_prime(0)
        )

    # ----------------------------
    # Prime Generator
    # ----------------------------

    def test_prime_generator(self):

        result = NumberTheory.primes(20)

        self.assertEqual(
            result,
            [2, 3, 5, 7, 11, 13, 17, 19]
        )

    # ----------------------------
    # GCD
    # ----------------------------

    def test_gcd(self):

        self.assertEqual(

            NumberTheory.gcd(12, 18),

            6

        )

    # ----------------------------
    # LCM
    # ----------------------------

    def test_lcm(self):

        self.assertEqual(

            NumberTheory.lcm(12, 18),

            36

        )

    # ----------------------------
    # Factorial
    # ----------------------------

    def test_factorial(self):

        self.assertEqual(

            NumberTheory.factorial(5),

            120

        )

    # ----------------------------
    # Fibonacci
    # ----------------------------

    def test_fibonacci(self):

        self.assertEqual(

            NumberTheory.fibonacci(8),

            [0,1,1,2,3,5,8,13]

        )

    # ----------------------------
    # Palindrome
    # ----------------------------

    def test_palindrome_true(self):

        self.assertTrue(

            NumberTheory.palindrome(121)

        )

    def test_palindrome_false(self):

        self.assertFalse(

            NumberTheory.palindrome(123)

        )

    # ----------------------------
    # Armstrong
    # ----------------------------

    def test_armstrong_true(self):

        self.assertTrue(

            NumberTheory.armstrong(153)

        )

    def test_armstrong_false(self):

        self.assertFalse(

            NumberTheory.armstrong(125)

        )

    # ----------------------------
    # Perfect Number
    # ----------------------------

    def test_perfect_true(self):

        self.assertTrue(

            NumberTheory.perfect(28)

        )

    def test_perfect_false(self):

        self.assertFalse(

            NumberTheory.perfect(20)

        )

    # ----------------------------
    # Factors
    # ----------------------------

    def test_factors(self):

        self.assertEqual(

            NumberTheory.factors(12),

            [1,2,3,4,6,12]

        )

    # ----------------------------
    # Edge Cases
    # ----------------------------

    def test_factorial_zero(self):

        self.assertEqual(

            NumberTheory.factorial(0),

            1

        )

    def test_fibonacci_zero(self):

        self.assertEqual(

            NumberTheory.fibonacci(0),

            []

        )

    def test_factors_prime(self):

        self.assertEqual(

            NumberTheory.factors(13),

            [1,13]

        )

    def test_gcd_same(self):

        self.assertEqual(

            NumberTheory.gcd(25,25),

            25

        )

    def test_lcm_same(self):

        self.assertEqual(

            NumberTheory.lcm(25,25),

            25

        )


if __name__ == "__main__":

    unittest.main(verbosity=2)