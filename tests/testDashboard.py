"""
tests/test_dashboard.py
"""

import unittest

from utils.dashboard import Dashboard


class TestDashboard(unittest.TestCase):

    def setUp(self):

        self.history = [

            {
                "expression": "2+3",
                "result": "5",
                "timestamp": "2026-07-13 10:00:00"
            },

            {
                "expression": "sqrt(144)",
                "result": "12",
                "timestamp": "2026-07-13 10:05:00"
            },

            {
                "expression": "sin(90)",
                "result": "1",
                "timestamp": "2026-07-13 10:10:00"
            },

            {
                "expression": "sqrt(25)",
                "result": "5",
                "timestamp": "2026-07-13 10:15:00"
            }

        ]

    # ------------------------------------

    def test_operation_statistics(self):

        stats = Dashboard.operation_statistics(
            self.history
        )

        self.assertEqual(
            stats["sqrt"],
            2
        )

        self.assertEqual(
            stats["sin"],
            1
        )

        self.assertEqual(
            stats["2+3"],
            1
        )

    # ------------------------------------

    def test_empty_statistics(self):

        stats = Dashboard.operation_statistics(
            []
        )

        self.assertEqual(
            stats,
            {}
        )

    # ------------------------------------

    def test_history_count(self):

        self.assertEqual(
            len(self.history),
            4
        )

    # ------------------------------------

    def test_latest_history(self):

        latest = self.history[-1]

        self.assertEqual(
            latest["result"],
            "5"
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)