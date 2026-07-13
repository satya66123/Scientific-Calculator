"""
utils/statistics.py

Statistics Utilities
"""

import statistics
import math


class StatisticsCalculator:

    @staticmethod
    def mean(data):

        return statistics.mean(data)

    @staticmethod
    def median(data):

        return statistics.median(data)

    @staticmethod
    def mode(data):

        return statistics.mode(data)

    @staticmethod
    def multimode(data):

        return statistics.multimode(data)

    @staticmethod
    def variance(data):

        return statistics.variance(data)

    @staticmethod
    def population_variance(data):

        return statistics.pvariance(data)

    @staticmethod
    def standard_deviation(data):

        return statistics.stdev(data)

    @staticmethod
    def population_standard_deviation(data):

        return statistics.pstdev(data)

    @staticmethod
    def maximum(data):

        return max(data)

    @staticmethod
    def minimum(data):

        return min(data)

    @staticmethod
    def total(data):

        return sum(data)

    @staticmethod
    def count(data):

        return len(data)

    @staticmethod
    def data_range(data):

        return max(data) - min(data)

    @staticmethod
    def geometric_mean(data):

        return statistics.geometric_mean(data)

    @staticmethod
    def harmonic_mean(data):

        return statistics.harmonic_mean(data)

    @staticmethod
    def median_low(data):

        return statistics.median_low(data)

    @staticmethod
    def median_high(data):

        return statistics.median_high(data)

    @staticmethod
    def median_grouped(data):

        return statistics.median_grouped(data)

    @staticmethod
    def quartiles(data):

        data = sorted(data)

        n = len(data)

        q2 = statistics.median(data)

        lower = data[:n // 2]

        upper = data[(n + 1) // 2:]

        q1 = statistics.median(lower)

        q3 = statistics.median(upper)

        return q1, q2, q3

    @staticmethod
    def interquartile_range(data):

        q1, _, q3 = StatisticsCalculator.quartiles(data)

        return q3 - q1

    @staticmethod
    def coefficient_of_variation(data):

        mean = statistics.mean(data)

        std = statistics.stdev(data)

        return (std / mean) * 100

    @staticmethod
    def factorial(n):

        return math.factorial(n)