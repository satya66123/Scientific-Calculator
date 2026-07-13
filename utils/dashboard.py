"""
utils/dashboard.py
"""

import streamlit as st


class Dashboard:

    @staticmethod
    def summary(history):

        st.subheader("📊 Dashboard")

        total = len(history)

        st.metric(
            "Total Calculations",
            total
        )

        if total == 0:
            st.info("No calculations yet.")
            return

        latest = history[-1]

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Latest Expression",
                latest["expression"]
            )

        with col2:

            st.metric(
                "Latest Result",
                latest["result"]
            )

    @staticmethod
    def operation_statistics(history):

        stats = {}

        for item in history:

            expression = item["expression"]

            operation = expression.split("(")[0]

            stats[operation] = stats.get(operation, 0) + 1

        return stats