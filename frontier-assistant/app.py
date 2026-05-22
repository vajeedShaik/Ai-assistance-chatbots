import streamlit as st
from openai import OpenAI

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="GPT-4 Assistant",
    page_icon="✦",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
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
    border-left: 2px solid #74aa9c !important;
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
    border-color: #74aa9c !important;
    box-shadow: 0 0 0 2px rgba(116,170,156,0.15) !important;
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
    border-color: #74aa9c !important;
    color: #74aa9c !important;
}

hr { border-color: #1e1e1e !important; }
.stSpinner > div { border-top-color: #74aa9c !important; }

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

# ── OpenAI client ─────────────────────────────────────────────────────────────
@st.cache_resource
def get_client():
    return OpenAI()  # reads OPENAI_API_KEY from environment

client = get_client()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "total_tokens" not in st.session_state:
    st.session_state.total_tokens = 0

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ✦ Settings")
    st.divider()

    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful, harmless, and honest AI assistant. Be concise and clear.",
        height=120,
        help="Instructions that shape how the assistant behaves.",
    )

    model = st.selectbox(
        "Model",
        ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"],
        index=0,
    )

    max_tokens = st.slider("Max tokens per reply", 256, 2048, 1024, 128)

    st.divider()
    st.markdown('<p>Tokens used this session</p>', unsafe_allow_html=True)
    st.markdown(f'<span class="token-badge">~{st.session_state.total_tokens:,} tokens</span>', unsafe_allow_html=True)

    st.divider()
    if st.button("🗑 Clear conversation"):
        st.session_state.messages = []
        st.session_state.total_tokens = 0
        st.rerun()

    st.divider()
    st.markdown("**Frontier Assistant** · OpenAI GPT-4  \nPart of the AI Eval Project")

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# ✦ GPT-4 Assistant")
st.markdown('<p class="subtitle">Frontier Model · OpenAI GPT-4 · Multi-turn</p>', unsafe_allow_html=True)
st.divider()

# ── Render chat history ───────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask me anything…"):

    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Build full messages list with system prompt
    full_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    # Call OpenAI API
    with st.chat_message("assistant"):
        with st.spinner(""):
            response = client.chat.completions.create(
                model=model,
                max_tokens=max_tokens,
                messages=full_messages,  # full history = memory
            )

        reply = response.choices[0].message.content
        st.markdown(reply)

        # Track token usage
        st.session_state.total_tokens += response.usage.total_tokens

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()
