"""
utils/number_theory.py
"""

import math


class NumberTheory:

    @staticmethod
    def is_prime(n):

        n = int(n)

        if n < 2:
            return False

        for i in range(2, int(math.sqrt(n)) + 1):

            if n % i == 0:
                return False

        return True

    @staticmethod
    def primes(limit):

        limit = int(limit)

        result = []

        for number in range(2, limit + 1):

            if NumberTheory.is_prime(number):
                result.append(number)

        return result

    @staticmethod
    def gcd(a, b):

        return math.gcd(int(a), int(b))

    @staticmethod
    def lcm(a, b):

        return abs(int(a * b)) // math.gcd(int(a), int(b))

    @staticmethod
    def factorial(n):

        return math.factorial(int(n))

    @staticmethod
    def fibonacci(count):

        count = int(count)

        series = []

        a, b = 0, 1

        for _ in range(count):

            series.append(a)

            a, b = b, a + b

        return series

    @staticmethod
    def palindrome(n):

        n = str(int(n))

        return n == n[::-1]

    @staticmethod
    def armstrong(n):

        n = str(int(n))

        digits = len(n)

        total = sum(int(i) ** digits for i in n)

        return total == int(n)

    @staticmethod
    def perfect(n):

        n = int(n)

        total = 0

        for i in range(1, n):

            if n % i == 0:
                total += i

        return total == n

    @staticmethod
    def factors(n):

        n = int(n)

        result = []

        for i in range(1, n + 1):

            if n % i == 0:
                result.append(i)

        return result