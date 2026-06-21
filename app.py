import os
import time

os.environ["TRANSFORMERS_VERBOSITY"] = "error"

import streamlit as st
from dotenv import load_dotenv
from rag_chain import build_chain

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Telecom AI Command Center",
    page_icon="📡",
    layout="wide",
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

.main {
    background-color: #0B1220;
}

.block-container {
    padding-top: 2rem;
}

.hero {
    padding: 28px;
    border-radius: 20px;
    background: linear-gradient(135deg,#0ea5e9,#2563eb);
    color: white;
    margin-bottom: 25px;
}

.stButton button {
    width: 100%;
    border-radius: 12px;
}

div[data-testid="stChatMessage"] {
    border-radius: 14px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD ENV
# --------------------------------------------------

load_dotenv()

# --------------------------------------------------
# SAMPLE QUESTIONS
# --------------------------------------------------

SAMPLE_QUESTIONS = [
    "Why is my mobile internet so slow?",
    "My calls keep dropping — what should I do?",
    "How do I activate international roaming?",
    "Why is my bill higher than usual this month?",
    "My phone shows SIM not detected after a restart",
    "How do I enable Wi-Fi calling?",
    "I was charged for roaming but had a bundle active",
    "How do I unlock my phone for another network?",
]

# --------------------------------------------------
# CHAIN
# --------------------------------------------------

@st.cache_resource
def get_chain():
    return build_chain()

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    try:
        st.image("assets/images.png", width=140)
    except:
        pass

    st.title("📡 Telecom AI")
    st.caption("AI Command Center")

    st.divider()

    st.subheader("Quick Questions")

    for q in SAMPLE_QUESTIONS:
        if st.button(q):
            st.session_state.pending_question = q

    st.divider()

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown(
        """
        <a href="https://github.com/Akash-Jitu/Telecom-AI-Command-Center"
           target="_blank">
            <button style="
                width:100%;
                padding:10px;
                border-radius:10px;
                cursor:pointer;
            ">
                ⭐ View GitHub Repository
            </button>
        </a>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
<h1>📡 Telecom AI Command Center</h1>
<p>
RAG-powered Telecom Support Assistant using
LangChain, ChromaDB, Hugging Face Embeddings and Groq.
</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --------------------------------------------------
# INPUT
# --------------------------------------------------

question = st.chat_input(
    "Describe your telecom issue..."
)

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

# --------------------------------------------------
# PROCESS QUESTION
# --------------------------------------------------

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        start_time = time.time()

        chain = get_chain()

        response = st.write_stream(
            chain.stream(question)
        )

        elapsed = round(
            time.time() - start_time,
            2
        )

        st.caption(
            f"⚡ Response generated in {elapsed} seconds"
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )