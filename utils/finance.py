import math


class FinanceCalculator:

    @staticmethod
    def simple_interest(principal, rate, time):
        return (principal * rate * time) / 100

    @staticmethod
    def compound_interest(principal, rate, time):
        amount = principal * ((1 + rate / 100) ** time)
        return amount - principal

    @staticmethod
    def emi(principal, annual_rate, months):

        r = annual_rate / (12 * 100)

        emi = (
            principal
            * r
            * ((1 + r) ** months)
        ) / (((1 + r) ** months) - 1)

        return emi

    @staticmethod
    def gst(price, gst_percent):
        gst = price * gst_percent / 100
        return price + gst

    @staticmethod
    def discount(price, discount_percent):
        return price - (
            price * discount_percent / 100
        )

    @staticmethod
    def profit(cost_price, selling_price):
        return selling_price - cost_price

    @staticmethod
    def loss(cost_price, selling_price):
        return cost_price - selling_price

    @staticmethod
    def profit_percentage(cost_price, selling_price):
        return (
            (selling_price - cost_price)
            / cost_price
        ) * 100

    @staticmethod
    def loss_percentage(cost_price, selling_price):
        return (
            (cost_price - selling_price)
            / cost_price
        ) * 100