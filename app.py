
import os
os.environ["TRANSFORMERS_VERBOSITY"] = "error"

import streamlit as st
from dotenv import load_dotenv
from rag_chain import build_chain

load_dotenv()

st.set_page_config(
    page_title="Telecom AI Assistant",
    page_icon="📡",
    layout="wide",
)
# UI
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 3rem;
    font-weight: 800;
    color: white;
    margin-bottom: 0.2rem;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Cards */
.metric-card {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 10px;
    border: 1px solid #334155;
}

/* Chat container */
.chat-container {
    border-radius: 20px;
}

/* Buttons */
.stButton > button {
    border-radius: 12px;
    border: none;
    padding: 10px;
    font-weight: 600;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 30px;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

SAMPLE_QUESTIONS = [
    "Why is my mobile internet so slow?",
    "My calls keep dropping — what should I do?",
    "How do I activate international roaming?",
    "Why is my bill higher than usual this month?",
    "My phone shows SIM not detected after a restart",
    "How do I enable Wi-Fi calling?",
    "I was charged for roaming but had a bundle active",
    "How do I unlock my phone for another network?"
]

@st.cache_resource
def get_chain():
    return build_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

# SIDEBAR 
with st.sidebar:

    st.markdown("## 📡 Telecom AI")
    st.caption("Powered by RAG + Groq")

    st.divider()

    st.markdown("""
    <div class="metric-card">
        <h3>81</h3>
        <p>Total Knowledge Chunks</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Quick Questions")

    for q in SAMPLE_QUESTIONS:
        if st.button(q, use_container_width=True):
            st.session_state.pending_question = q

    st.divider()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

#  HEADER 
st.markdown(
    '<div class="main-title">🤖 Telecom Customer Care Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Instant support for billing, SIM, roaming, calls, internet and account issues</div>',
    unsafe_allow_html=True
)

# CHAT HISTORY 
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# INPUT 
question = st.chat_input("Ask your query or select a quick question...")

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

#  PROCESS 
if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base..."):
            chain = get_chain()
            response = st.write_stream(chain.stream(question))

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

#  FOOTER 
st.markdown(
    """
    <div class="footer">
        Built with Streamlit • LangChain • ChromaDB • Groq
    </div>
    """,
    unsafe_allow_html=True
)

