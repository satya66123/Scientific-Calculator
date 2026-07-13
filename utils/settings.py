"""
utils/settings.py
"""

import streamlit as st


class Settings:

    DEFAULTS = {

        "theme": "Light",

        "precision": 4,

        "angle_mode": "Degrees",

        "history_limit": 100,

        "show_examples": True

    }

    @classmethod
    def initialize(cls):

        for key, value in cls.DEFAULTS.items():

            if key not in st.session_state:

                st.session_state[key] = value

    @classmethod
    def theme(cls):

        return st.session_state.theme

    @classmethod
    def precision(cls):

        return st.session_state.precision

    @classmethod
    def angle_mode(cls):

        return st.session_state.angle_mode

    @classmethod
    def history_limit(cls):

        return st.session_state.history_limit

    @classmethod
    def show_examples(cls):

        return st.session_state.show_examples