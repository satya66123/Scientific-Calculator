import streamlit as st

THEMES = {

    "Light": {
    "background": "#FFFFFF",
    "sidebar": "#F3F4F6",
    "text": "#111827",
    "primary": "#2563EB",
    "secondary": "#F8FAFC",
    "border": "#D1D5DB"
},

    "Dark": {

        "background": "#0E1117",
        "sidebar": "#161B22",
        "text": "#FFFFFF",
        "primary": "#3B82F6",
        "secondary": "#262730"

    },

    "Sunset": {

        "background": "#FFF7ED",
        "sidebar": "#FFEDD5",
        "text": "#7C2D12",
        "primary": "#EA580C",
        "secondary": "#FED7AA"

    },
    "Ocean": {
        "background": "#F0F9FF",
        "sidebar": "#E0F2FE",
        "text": "#0C4A6E",
        "primary": "#0284C7",
        "secondary": "#BAE6FD"
    },

    "Forest": {
        "background": "#F0FDF4",
        "sidebar": "#DCFCE7",
        "text": "#14532D",
        "primary": "#16A34A",
        "secondary": "#BBF7D0"
    },

    "Royal Purple": {
        "background": "#FAF5FF",
        "sidebar": "#F3E8FF",
        "text": "#581C87",
        "primary": "#7C3AED",
        "secondary": "#DDD6FE"
    },

    "Rose": {
        "background": "#FFF1F2",
        "sidebar": "#FFE4E6",
        "text": "#881337",
        "primary": "#E11D48",
        "secondary": "#FECDD3"
    },

    "Gold": {
        "background": "#FFFBEB",
        "sidebar": "#FEF3C7",
        "text": "#78350F",
        "primary": "#D97706",
        "secondary": "#FDE68A"
    },

    "Midnight": {
        "background": "#111827",
        "sidebar": "#1F2937",
        "text": "#F9FAFB",
        "primary": "#60A5FA",
        "secondary": "#374151"
    },

    "Crimson": {
        "background": "#FEF2F2",
        "sidebar": "#FEE2E2",
        "text": "#7F1D1D",
        "primary": "#DC2626",
        "secondary": "#FECACA"
    }

}

def apply_theme(theme_name):

    # noinspection PyGlobalUndefined
    global tab_text, tab_active, input_bg, input_text
    theme = THEMES[theme_name]
    if theme_name == "Dark":

        tab_text = "#FFFFFF"
        tab_active = "#60A5FA"
        input_bg = "#1F2937"
        input_text = "#FFFFFF"

    elif theme_name == "Light":

        tab_text = "#111827"
        tab_active = "#2563EB"
        input_bg = "#F8FAFC"
        input_text = "#111827"

    elif theme_name == "Sunset":

        tab_text = "#7C2D12"
        tab_active = "#EA580C"
        input_bg = "#FFF7ED"
        input_text = "#7C2D12"

    elif theme_name == "Ocean":

        tab_text = "#0C4A6E"
        tab_active = "#0284C7"
        input_bg = "#E0F2FE"
        input_text = "#0C4A6E"

    elif theme_name == "Forest":

        tab_text = "#14532D"
        tab_active = "#16A34A"
        input_bg = "#DCFCE7"
        input_text = "#14532D"

    elif theme_name == "Royal Purple":

        tab_text = "#581C87"
        tab_active = "#7C3AED"
        input_bg = "#F3E8FF"
        input_text = "#581C87"

    elif theme_name == "Rose":

        tab_text = "#881337"
        tab_active = "#E11D48"
        input_bg = "#FFE4E6"
        input_text = "#881337"

    elif theme_name == "Gold":

        tab_text = "#78350F"
        tab_active = "#D97706"
        input_bg = "#FEF3C7"
        input_text = "#78350F"

    elif theme_name == "Midnight":

        tab_text = "#F9FAFB"
        tab_active = "#60A5FA"
        input_bg = "#1F2937"
        input_text = "#F9FAFB"

    elif theme_name == "Crimson":

        tab_text = "#7F1D1D"
        tab_active = "#DC2626"
        input_bg = "#FEE2E2"
        input_text = "#7F1D1D"

    else:

        tab_text = "#111827"
        tab_active = "#2563EB"
        input_bg = "#F8FAFC"
        input_text = "#111827"

    st.markdown(f"""
    <style>

    /* Tabs */

    button[data-baseweb="tab"] {{
        color: {tab_text} !important;
        font-weight: 600 !important;
    }}

    button[data-baseweb="tab"][aria-selected="true"] {{
        color: {tab_active} !important;
        border-bottom: 3px solid {tab_active} !important;
    }}

    /* Text Input */

    .stTextInput input {{
        background: {input_bg};
        color: {input_text};
    }}

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        f"""
<style>

/* Main App */

.stApp {{

    background-color: {theme['background']};
    color: {theme['text']};

}}


/* Sidebar */

section[data-testid="stSidebar"] {{

    background-color: {theme['sidebar']};

}}


/* Sidebar Text */

section[data-testid="stSidebar"] * {{

    color: {theme['text']} !important;

}}

.stButton > button {{

    background-color: {theme['primary']};
    color: white;

}}


/* Buttons */

.stButton>button {{

    background-color: {theme['primary']};
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;

}}

.stButton>button:hover {{

    background-color: {theme['primary']};
    opacity: 0.90;

}}


/* Text Input */

.stTextInput input {{

    background-color: {theme['secondary']};
    color: {theme['text']};

}}




/* Select Box */

.stSelectbox div[data-baseweb="select"]>div {{

    background-color: {theme['secondary']};
    color: {theme['text']};

}}


/* Text Area */

.stTextArea textarea {{

    background-color: {theme['secondary']};
    color: {theme['text']};

}}


/* Metric Cards */

div[data-testid="metric-container"] {{

    background-color: {theme['secondary']};
    border-radius:10px;
    padding:10px;

}}






</style>

""",
        unsafe_allow_html=True,
    )

    st.markdown("""
    <style>

    /* App Padding */

    .block-container{
        padding-top: 1.5rem;
        padding-bottom: 1rem;
    }

    /* Keep Header Visible */

    header {
        visibility: visible !important;
        display: block !important;
        color: white !important;
        background: black !important;
        }
    
    

    /* Hide Footer */

    footer{
                visibility: visible !important;
                display: block !important;
                color: white !important;
                background : black !important;
                text-align: center !important;

    }

    </style>
    """, unsafe_allow_html=True)