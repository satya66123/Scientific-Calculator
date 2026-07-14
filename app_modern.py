"""
app.py

Scientific Calculator
"""

import streamlit as st

from agents.calculator_agent import CalculatorAgent
from utils.theme import THEMES, apply_theme



# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(

    page_title="Scientific Calculator",

    page_icon="🧮",

    layout="wide",

    initial_sidebar_state="expanded"

)


# -------------------------------------------------
# Themes
# -------------------------------------------------

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

with st.sidebar:

    st.subheader("🎨 Theme")

    st.session_state.theme = st.selectbox(

        "Choose Theme",

        list(THEMES.keys()),

        index=list(THEMES.keys()).index(

            st.session_state.theme

        )

    )

apply_theme(st.session_state.theme)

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




# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("""
<style>

.custom-footer{

    position:fixed;

    bottom:0;

    left:0;
    right:0;

    width:calc(100vw - --var(sidebar-width));

    height:44px;

    background:#000000;

    color:#FFFFFF;

    
    display:grid;

    place-items:center;

    font-size:14px;

    font-weight:600;

    border-top:1px solid #30363D;

    box-sizing:border-box;

    z-index:99999;

}

/* Footer Text */

.custom-footer p{

    margin:0;

    padding:0;

    
    
    
}

/* Sidebar */

section[data-testid="stSidebar"]{

    border-right:1px solid #30363D;

}

</style>

<div class="custom-footer">



Scientific Calculator v2.0 | Python • Streamlit • SymPy



</div>

""", unsafe_allow_html=True)