"""
utils/history.py

Calculation History Manager
"""

from datetime import datetime
import streamlit as st


class HistoryManager:

    SESSION_KEY = "calculator_history"

    @classmethod
    def initialize(cls):
        """Initialize history storage."""
        if cls.SESSION_KEY not in st.session_state:
            st.session_state[cls.SESSION_KEY] = []

    @classmethod
    def add(cls, expression: str, result: str):
        """Add a new calculation."""

        cls.initialize()

        st.session_state[cls.SESSION_KEY].append(
            {
                "expression": expression,
                "result": result,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        )

    @classmethod
    def get_all(cls):
        """Return all calculations."""

        cls.initialize()

        return st.session_state[cls.SESSION_KEY]

    @classmethod
    def clear(cls):
        """Clear all history."""

        st.session_state[cls.SESSION_KEY] = []

    @classmethod
    def delete(cls, index: int):
        """Delete one calculation."""

        cls.initialize()

        if 0 <= index < len(st.session_state[cls.SESSION_KEY]):
            del st.session_state[cls.SESSION_KEY][index]

    @classmethod
    def search(cls, keyword: str):
        """Search history."""

        cls.initialize()

        keyword = keyword.lower()

        return [
            item
            for item in st.session_state[cls.SESSION_KEY]
            if keyword in item["expression"].lower()
            or keyword in item["result"].lower()
        ]

    @classmethod
    def count(cls):
        """Number of calculations."""

        cls.initialize()

        return len(st.session_state[cls.SESSION_KEY])

    @classmethod
    def latest(cls):
        """Return latest calculation."""

        cls.initialize()

        if not st.session_state[cls.SESSION_KEY]:
            return None

        return st.session_state[cls.SESSION_KEY][-1]

    @classmethod
    def delete(cls, index):

        cls.initialize()

        if 0 <= index < len(st.session_state[cls.SESSION_KEY]):
            del st.session_state[cls.SESSION_KEY][index]

    @classmethod
    def search(cls, keyword):

        cls.initialize()

        keyword = keyword.lower()

        return [

            item

            for item in st.session_state[cls.SESSION_KEY]

            if keyword in item["expression"].lower()

               or keyword in item["result"].lower()

        ]

    @classmethod
    def count(cls):

        cls.initialize()

        return len(st.session_state[cls.SESSION_KEY])

    @classmethod
    def latest(cls):

        cls.initialize()

        if not st.session_state[cls.SESSION_KEY]:
            return None

        return st.session_state[cls.SESSION_KEY][-1]