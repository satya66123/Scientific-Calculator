"""
tests/test_converter.py
"""

import unittest

from utils.converter import UnitConverter


class TestUnitConverter(unittest.TestCase):

    # ----------------------------
    # Length
    # ----------------------------

    def test_meter_to_kilometer(self):
        self.assertEqual(
            UnitConverter.meter_to_kilometer(1000),
            1
        )

    def test_kilometer_to_meter(self):
        self.assertEqual(
            UnitConverter.kilometer_to_meter(2),
            2000
        )

    def test_meter_to_centimeter(self):
        self.assertEqual(
            UnitConverter.meter_to_centimeter(5),
            500
        )

    def test_centimeter_to_meter(self):
        self.assertEqual(
            UnitConverter.centimeter_to_meter(250),
            2.5
        )

    def test_inch_to_cm(self):
        self.assertAlmostEqual(
            UnitConverter.inch_to_cm(10),
            25.4,
            places=2
        )

    def test_cm_to_inch(self):
        self.assertAlmostEqual(
            UnitConverter.cm_to_inch(25.4),
            10,
            places=2
        )

    def test_foot_to_meter(self):
        self.assertAlmostEqual(
            UnitConverter.foot_to_meter(10),
            3.048,
            places=3
        )

    def test_meter_to_foot(self):
        self.assertAlmostEqual(
            UnitConverter.meter_to_foot(3.048),
            10,
            places=2
        )

    # ----------------------------
    # Weight
    # ----------------------------

    def test_kg_to_gram(self):
        self.assertEqual(
            UnitConverter.kg_to_gram(5),
            5000
        )

    def test_gram_to_kg(self):
        self.assertEqual(
            UnitConverter.gram_to_kg(5000),
            5
        )

    def test_kg_to_pound(self):
        self.assertAlmostEqual(
            UnitConverter.kg_to_pound(1),
            2.20462,
            places=5
        )

    def test_pound_to_kg(self):
        self.assertAlmostEqual(
            UnitConverter.pound_to_kg(2.20462),
            1,
            places=4
        )

    # ----------------------------
    # Temperature
    # ----------------------------

    def test_celsius_to_fahrenheit(self):
        self.assertEqual(
            UnitConverter.celsius_to_fahrenheit(0),
            32
        )

    def test_fahrenheit_to_celsius(self):
        self.assertEqual(
            round(UnitConverter.fahrenheit_to_celsius(32), 2),
            0
        )

    def test_celsius_to_kelvin(self):
        self.assertEqual(
            UnitConverter.celsius_to_kelvin(0),
            273.15
        )

    def test_kelvin_to_celsius(self):
        self.assertEqual(
            UnitConverter.kelvin_to_celsius(273.15),
            0
        )

    # ----------------------------
    # Speed
    # ----------------------------

    def test_kmh_to_ms(self):
        self.assertEqual(
            UnitConverter.kmh_to_ms(36),
            10
        )

    def test_ms_to_kmh(self):
        self.assertEqual(
            UnitConverter.ms_to_kmh(10),
            36
        )

    # ----------------------------
    # Time
    # ----------------------------

    def test_hour_to_minute(self):
        self.assertEqual(
            UnitConverter.hour_to_minute(2),
            120
        )

    def test_minute_to_hour(self):
        self.assertEqual(
            UnitConverter.minute_to_hour(120),
            2
        )

    def test_day_to_hour(self):
        self.assertEqual(
            UnitConverter.day_to_hour(3),
            72
        )

    def test_hour_to_day(self):
        self.assertEqual(
            UnitConverter.hour_to_day(48),
            2
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)