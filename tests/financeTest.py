"""
tests/test_finance.py
"""

import unittest

from utils.finance import FinanceCalculator


class TestFinanceCalculator(unittest.TestCase):

    # ----------------------------
    # Simple Interest
    # ----------------------------

    def test_simple_interest(self):

        result = FinanceCalculator.simple_interest(
            1000,
            10,
            2
        )

        self.assertEqual(result, 200)

    # ----------------------------
    # Compound Interest
    # ----------------------------

    def test_compound_interest(self):

        result = FinanceCalculator.compound_interest(
            1000,
            10,
            2
        )

        self.assertAlmostEqual(
            result,
            210,
            places=2
        )

    # ----------------------------
    # EMI
    # ----------------------------

    def test_emi(self):

        result = FinanceCalculator.emi(
            100000,
            10,
            12
        )

        self.assertGreater(result, 0)

    # ----------------------------
    # GST
    # ----------------------------

    def test_gst(self):

        result = FinanceCalculator.gst(
            1000,
            18
        )

        self.assertEqual(result, 1180)

    # ----------------------------
    # Discount
    # ----------------------------

    def test_discount(self):

        result = FinanceCalculator.discount(
            1000,
            10
        )

        self.assertEqual(result, 900)

    # ----------------------------
    # Profit
    # ----------------------------

    def test_profit(self):

        result = FinanceCalculator.profit(
            1000,
            1300
        )

        self.assertEqual(result, 300)

    # ----------------------------
    # Loss
    # ----------------------------

    def test_loss(self):

        result = FinanceCalculator.loss(
            1500,
            1200
        )

        self.assertEqual(result, 300)

    # ----------------------------
    # Profit Percentage
    # ----------------------------

    def test_profit_percentage(self):

        result = FinanceCalculator.profit_percentage(
            1000,
            1200
        )

        self.assertEqual(result, 20)

    # ----------------------------
    # Loss Percentage
    # ----------------------------

    def test_loss_percentage(self):

        result = FinanceCalculator.loss_percentage(
            1000,
            900
        )

        self.assertEqual(result, 10)

    # ----------------------------
    # Zero Interest
    # ----------------------------

    def test_zero_interest(self):

        result = FinanceCalculator.simple_interest(
            1000,
            0,
            5
        )

        self.assertEqual(result, 0)

    # ----------------------------
    # Zero Discount
    # ----------------------------

    def test_zero_discount(self):

        result = FinanceCalculator.discount(
            1000,
            0
        )

        self.assertEqual(result, 1000)

    # ----------------------------
    # Zero GST
    # ----------------------------

    def test_zero_gst(self):

        result = FinanceCalculator.gst(
            1000,
            0
        )

        self.assertEqual(result, 1000)


if __name__ == "__main__":

    unittest.main(verbosity=2)