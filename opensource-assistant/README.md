# 🤖 Open Source Assistant — Qwen 2.5 (HuggingFace)

A multi-turn conversational AI assistant powered by **Qwen 2.5** via HuggingFace Inference API, built with Streamlit.

---

## Features
- Multi-turn conversations with full short-term memory
- Adjustable system prompt
- Model selector (Qwen 72B / 7B / Coder)
- Clean, minimal dark UI
- 100% Free to run!

---

## Setup

### 1. Get your FREE HuggingFace token
👉 https://huggingface.co/settings/tokens
- Sign up / Log in
- Click **"New Token"**
- Select **"Read"** permission
- Copy the token

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your token

**Windows:**
```bash
set HF_TOKEN=your_token_here
```
**Mac/Linux:**
```bash
export HF_TOKEN=your_token_here
```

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
HuggingFace Inference API (huggingface_hub)
    ↓
Qwen 2.5 72B Instruct Model (hosted on HuggingFace)
    ↓
Response rendered in chat UI
```

**Memory** is handled by passing the full `messages` list on every API call.

---

## Tradeoffs
| Decision | Why |
|---|---|
| HuggingFace Inference API | No GPU needed locally, free to use |
| Qwen 2.5 72B | Best quality open source model available |
| Streamlit | Fast to build, easy to demo |
| Session state only | Simple short-term memory, resets on refresh |
