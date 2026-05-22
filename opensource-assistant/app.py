import streamlit as st
from huggingface_hub import InferenceClient
import os

st.set_page_config(
    page_title="Qwen 2.5 Assistant",
    page_icon="🤖",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0e0e0e;
    color: #f0ece4;
}

#MainMenu, footer, header { visibility: hidden; }

.block-container {
    max-width: 740px;
    padding-top: 2.5rem;
    padding-bottom: 6rem;
}

h1 {
    font-family: 'DM Serif Display', serif !important;
    font-size: 2.2rem !important;
    color: #f0ece4 !important;
    letter-spacing: -0.5px;
    margin-bottom: 0.2rem !important;
}

.subtitle {
    font-size: 0.85rem;
    color: #6b6b6b;
    margin-bottom: 2rem;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.stChatMessage {
    background: transparent !important;
    border: none !important;
    padding: 0.6rem 0 !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: #1a1a1a !important;
    border-radius: 12px !important;
    padding: 0.8rem 1rem !important;
    border-left: 2px solid #f97316 !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background: #141414 !important;
    border-radius: 12px !important;
    padding: 0.8rem 1rem !important;
    border-left: 2px solid #3a3a3a !important;
}

.stChatInput textarea {
    background-color: #1a1a1a !important;
    color: #f0ece4 !important;
    border: 1px solid #2e2e2e !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
}

.stChatInput textarea:focus {
    border-color: #f97316 !important;
    box-shadow: 0 0 0 2px rgba(249,115,22,0.15) !important;
}

[data-testid="stSidebar"] {
    background-color: #0a0a0a !important;
    border-right: 1px solid #1e1e1e;
}

[data-testid="stSidebar"] .stMarkdown p {
    color: #888 !important;
    font-size: 0.82rem;
}

.stButton > button {
    background-color: #1a1a1a !important;
    color: #f0ece4 !important;
    border: 1px solid #2e2e2e !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.85rem !important;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #f97316 !important;
    color: #f97316 !important;
}

hr { border-color: #1e1e1e !important; }
.stSpinner > div { border-top-color: #f97316 !important; }

.token-badge {
    display: inline-block;
    background: #1a1a1a;
    border: 1px solid #2e2e2e;
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 0.75rem;
    color: #666;
    margin-top: 0.3rem;
}
</style>
""", unsafe_allow_html=True)


api_key = os.environ.get("HF_TOKEN")
if not api_key:
    st.error("⚠️ HF_TOKEN not set! Run: set HF_TOKEN=your_huggingface_token")
    st.stop()

client = InferenceClient(
    provider="hf-inference",
    api_key=api_key,
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "msg_count" not in st.session_state:
    st.session_state.msg_count = 0

with st.sidebar:
    st.markdown("### 🤖 Settings")
    st.divider()

    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful, harmless, and honest AI assistant. Be concise and clear.",
        height=120,
    )

    model_name = st.selectbox(
        "Model",
        [
            "Qwen/Qwen2.5-72B-Instruct",
            "Qwen/Qwen2.5-7B-Instruct",
            "Qwen/Qwen2.5-Coder-32B-Instruct",
        ],
        index=0,
    )

    max_tokens = st.slider("Max tokens per reply", 256, 2048, 1024, 128)

    st.divider()
    st.markdown('<p>Messages this session</p>', unsafe_allow_html=True)
    st.markdown(f'<span class="token-badge">{st.session_state.msg_count} messages</span>', unsafe_allow_html=True)

    st.divider()
    if st.button("🗑 Clear conversation"):
        st.session_state.messages = []
        st.session_state.msg_count = 0
        st.rerun()

    st.divider()
    st.markdown("**Open Source Assistant** · Qwen 2.5  \nPart of the AI Eval Project")


st.markdown("# 🤖 Qwen 2.5 Assistant")
st.markdown('<p class="subtitle">Open Source Model · Qwen 2.5 · Multi-turn</p>', unsafe_allow_html=True)
st.divider()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask me anything…"):


    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)


    full_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner(""):
            response = client.chat.completions.create(
                model=model_name,
                messages=full_messages,   # full history = memory
                max_tokens=max_tokens,
            )

        reply = response.choices[0].message.content
        st.markdown(reply)
        st.session_state.msg_count += 1

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()
