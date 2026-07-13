"""
utils/converter.py
"""

class UnitConverter:

    # ----------------------------
    # Length
    # ----------------------------

    @staticmethod
    def meter_to_kilometer(value):
        return value / 1000

    @staticmethod
    def kilometer_to_meter(value):
        return value * 1000

    @staticmethod
    def meter_to_centimeter(value):
        return value * 100

    @staticmethod
    def centimeter_to_meter(value):
        return value / 100

    @staticmethod
    def inch_to_cm(value):
        return value * 2.54

    @staticmethod
    def cm_to_inch(value):
        return value / 2.54

    @staticmethod
    def foot_to_meter(value):
        return value * 0.3048

    @staticmethod
    def meter_to_foot(value):
        return value / 0.3048

    # ----------------------------
    # Weight
    # ----------------------------

    @staticmethod
    def kg_to_gram(value):
        return value * 1000

    @staticmethod
    def gram_to_kg(value):
        return value / 1000

    @staticmethod
    def kg_to_pound(value):
        return value * 2.20462

    @staticmethod
    def pound_to_kg(value):
        return value / 2.20462

    # ----------------------------
    # Temperature
    # ----------------------------

    @staticmethod
    def celsius_to_fahrenheit(value):
        return (value * 9 / 5) + 32

    @staticmethod
    def fahrenheit_to_celsius(value):
        return (value - 32) * 5 / 9

    @staticmethod
    def celsius_to_kelvin(value):
        return value + 273.15

    @staticmethod
    def kelvin_to_celsius(value):
        return value - 273.15

    # ----------------------------
    # Speed
    # ----------------------------

    @staticmethod
    def kmh_to_ms(value):
        return value / 3.6

    @staticmethod
    def ms_to_kmh(value):
        return value * 3.6

    # ----------------------------
    # Time
    # ----------------------------

    @staticmethod
    def hour_to_minute(value):
        return value * 60

    @staticmethod
    def minute_to_hour(value):
        return value / 60

    @staticmethod
    def day_to_hour(value):
        return value * 24

    @staticmethod
    def hour_to_day(value):
        return value / 24