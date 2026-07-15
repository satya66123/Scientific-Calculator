import streamlit as st

from agents.ai_calculator_agent import AICalculatorAgent
from agents.graph_agent import GraphAgent
from agents.history_agent import HistoryAgent
from agents.export_agent import ExportAgent
from utils.theme import THEMES, apply_theme
from datetime import datetime
import re

import os

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="AI Scientific Calculator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

os.makedirs("exports", exist_ok=True)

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



if "history" not in st.session_state:

    st.session_state.history = HistoryAgent()

# --------------------------------------------------
# Models
# --------------------------------------------------

PROVIDERS = {

    "Ollama": [

        "qwen2.5:1.5b",
        "gemma2:2b",
        "phi3:latest",
        "gemma3:4b",
        "mistral:latest",
        "llama3:8b",
        "llama3.1:8b",
        "qwen3:8b",
        "deepseek-coder:latest"

    ],

    "OpenAI": [

        "gpt-5.5"

    ],

    "Anthropic": [

        "claude-sonnet"

    ]

}

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "provider" not in st.session_state:
    st.session_state.provider = "Ollama"

if "model" not in st.session_state:
    st.session_state.model = "qwen3:8b"

if "question" not in st.session_state:
    st.session_state.question = ""

if "response" not in st.session_state:
    st.session_state.response = ""

if "generated" not in st.session_state:
    st.session_state.generated = False

if "graph_file" not in st.session_state:
    st.session_state.graph_file = None

graph_agent = GraphAgent()

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 AI Settings")

    st.divider()

    provider = st.selectbox(

        "AI Provider",

        list(PROVIDERS.keys()),

        index=list(PROVIDERS.keys()).index(
            st.session_state.provider
        )

    )

    st.session_state.provider = provider

    model = st.selectbox(

        "Model",

        PROVIDERS[provider]

    )

    st.session_state.model = model

    st.divider()

    temperature = st.slider(

        "Temperature",

        0.0,

        1.0,

        0.2,

        0.1

    )

    max_tokens = st.slider(

        "Max Tokens",

        128,

        4096,

        1024,

        128

    )

    st.divider()

    st.metric(

        "Current Provider",

        st.session_state.provider

    )

    st.metric(

        "Current Model",

        st.session_state.model

    )

    st.divider()

    st.metric(

        "Questions Asked",

        st.session_state.history.total()

    )

    if st.button(

            "🗑 Clear History",

            use_container_width=True

    ):
        st.session_state.history.clear()

        st.rerun()

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("🤖 AI Scientific Calculator")

st.caption(
    "Natural Language Mathematical Assistant"
)

st.divider()

# --------------------------------------------------
# AI Prompt
# --------------------------------------------------

prompt = st.text_area(

    "Ask Anything",

    height=170,

    placeholder="""
Examples

What is sqrt(625)?

Solve x²+5x+6=0

Explain Pythagoras theorem

Differentiate x³+5x

Integrate sin(x)

Find determinant of matrix

"""

)


# --------------------------------------------------
# Buttons
# --------------------------------------------------

c1, c2 = st.columns(2)

with c1:

    generate = st.button(
        "🚀 Generate",
        use_container_width=True
    )

with c2:

    clear = st.button(
        "🧹 Clear",
        use_container_width=True
    )




st.divider()


if generate:

    if not prompt.strip():

        st.warning("Please enter a mathematical question.")

    else:

        with st.spinner("🤖 AI is thinking..."):

            agent = AICalculatorAgent(

                st.session_state.provider,

                st.session_state.model

            )

            response = agent.solve(prompt)

            st.session_state.question = prompt
            st.session_state.response = response
            st.session_state.generated = True

            st.session_state.history.add(

                prompt,
                response,
                st.session_state.provider,
                st.session_state.model

            )

# --------------------------------------------------
# AI Response
# --------------------------------------------------

if st.session_state.generated:



    st.subheader("🤖 AI Response")

    st.write(st.session_state.response)

    graph_keywords = [

        "plot",

        "graph",

        "draw"

    ]

    is_graph = any(

        word in prompt.lower()

        for word in graph_keywords

    )

    if is_graph:

        text = prompt.lower()

        text = text.replace("^", "**")

        text = text.replace("²", "**2")

        text = text.replace("³", "**3")

        text = re.sub(r"^(plot|graph|draw)\s+", "", text)

        start = -10
        end = 10

        match = re.search(

            r"in\s+the\s+interval\s*\(\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)\s*\)",

            text

        )

        if match:
            start = float(match.group(1))

            end = float(match.group(2))

            text = re.sub(

                r"in\s+the\s+interval\s*\(.*?\)",

                "",

                text

            )

        expression = text.strip()

        st.write(expression)

        st.write(start)

        st.write(end)

        figure, graph_file = graph_agent.plot(

            expression,

            start,

            end

        )

        st.pyplot(

            figure,

            use_container_width=True

        )

        st.session_state.graph_file = graph_file





# --------------------------------------------------
# Export
# --------------------------------------------------

if st.session_state.generated:

    st.divider()

    st.subheader("📤 Export")

    export_format = st.selectbox(

        "Export Format",

        [

            "PDF",

            "DOCX",

            "Markdown",

            "TXT"

        ]

    )

    exporter = ExportAgent(

        st.session_state.question,

        st.session_state.response,

        st.session_state.provider,

        st.session_state.model,

        st.session_state.graph_file

    )

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if export_format == "TXT":

        filename = f"exports/AI_Response_{timestamp}.txt"

        exporter.export_txt(filename)

    elif export_format == "PDF":

        filename = f"exports/AI_Response_{timestamp}.pdf"

        exporter.export_pdf(filename)

    elif export_format == "DOCX":

        filename = f"exports/AI_Response_{timestamp}.docx"

        exporter.export_docx(filename)

    else:

        filename = f"exports/AI_Response_{timestamp}.md"

        exporter.export_markdown(filename)

    with open(filename, "rb") as file:

        st.download_button(

            "📥 Download",

            data=file,

            file_name=os.path.basename(filename),

            use_container_width=True

        )


if clear:

    st.session_state.response = ""

    st.session_state.question = ""

    st.session_state.generated = False

    st.session_state.graph_file = None

    st.rerun()


st.divider()

st.subheader("🕘 History")

history = st.session_state.history.get_all()

if history:

    for item in reversed(history):

        with st.expander(item["question"]):

            st.write("**Answer**")

            st.write(item["answer"])

            st.caption(

                f'{item["provider"]} | {item["model"]} | {item["timestamp"]}'

            )

else:

    st.info("No history available.")





st.divider()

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



AI Scientific Calculator v2.0 | Python • Streamlit 



</div>

""", unsafe_allow_html=True)