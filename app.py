"""
app.py

Scientific Calculator
"""

import streamlit as st

from agents.calculator_agent import CalculatorAgent


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(

    page_title="Scientific Calculator",

    page_icon="🧮",

    layout="wide",

    initial_sidebar_state="expanded"

)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------

st.markdown(

    """
<style>

.block-container{

    padding-top:1.5rem;

    padding-bottom:1rem;

}

footer{

    visibility:hidden;

}

header{

    visibility:hidden;

}

</style>
""",

    unsafe_allow_html=True

)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🧮 Scientific Calculator")

st.caption(

    "Professional Scientific Calculator built using Streamlit and SymPy"

)

st.divider()

# --------------------------------------------------
# Calculator
# --------------------------------------------------

calculator = CalculatorAgent()

calculator.render()

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(

    "Scientific Calculator v2.0 | Python • Streamlit • SymPy"

)