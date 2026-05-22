# ✦ Frontier Assistant — GPT-4 (OpenAI)

A multi-turn conversational AI assistant powered by **GPT-4** via the OpenAI API, built with Streamlit.

---

## Features
- Multi-turn conversations with full short-term memory
- Adjustable system prompt (change personality/behavior live)
- Model selector (GPT-4o / GPT-4o-mini / GPT-3.5-turbo)
- Token usage tracker
- Clean, minimal dark UI

---

## Setup

### 1. Clone & navigate
```bash
cd frontier-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your API key

**Windows:**
```bash
set OPENAI_API_KEY=your_key_here
```
**Mac/Linux:**
```bash
export OPENAI_API_KEY=your_key_here
```
Get a key at: https://platform.openai.com/api-keys

### 4. Run
```bash
streamlit run app.py
```

Opens at: http://localhost:8501

---

## Architecture

```
User input
    ↓
Streamlit UI (app.py)
    ↓
st.session_state.messages  ← stores full conversation history (short-term memory)
    ↓
OpenAI Python SDK → /v1/chat/completions
    ↓
GPT-4o Model
    ↓
Response rendered in chat UI
```

**Memory** is handled by passing the entire `messages` list to the API on every call — this is the standard "context window as memory" pattern.

---

## Tradeoffs
| Decision | Why |
|---|---|
| Streamlit | Fast to build, easy to share, no JS needed |
| Full history passed each call | Simple & reliable; tradeoff is token cost grows with conversation length |
| Session state only | No database; memory resets on page refresh (short-term only) |
| GPT-4o as default | Best quality; can switch to GPT-4o-mini to save costs |
