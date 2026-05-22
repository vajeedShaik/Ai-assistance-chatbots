# 🤖 AI Assistant Evaluation Project

A side-by-side comparison of two AI personal assistants:
- **Frontier Assistant** — Google Gemini 2.0 Flash (hosted API)
- **Open Source Assistant** — Qwen 2.5 72B (HuggingFace Inference API)

Both assistants support multi-turn conversations, short-term memory, and basic assistant behavior — built with Streamlit.

---

## 📁 Project Structure

```
my-ai-assistant/
│
├── 📁 frontier-assistant/        ← Chatbot 1 (Google Gemini)
│   ├── app.py                    ← Main Streamlit app
│   ├── requirements.txt          ← Dependencies
│   └── README.md                 ← Setup instructions
│
├── 📁 opensource-assistant/      ← Chatbot 2 (Qwen 2.5)
│   ├── app.py                    ← Main Streamlit app
│   ├── requirements.txt          ← Dependencies
│   └── README.md                 ← Setup instructions
│
├── 📁 evaluation/                ← Evaluation results
│   └── evaluation_report.pdf    ← Comparison report with charts
│
└── 📄 README.md                  ← You are here
```

---

## 🚀 Quick Start

### Chatbot 1 — Frontier Assistant (Gemini)

```bash
# 1. Navigate to folder
cd frontier-assistant

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set API key (get it free at https://aistudio.google.com/apikey)
set GEMINI_API_KEY=your_key_here        # Windows
export GEMINI_API_KEY=your_key_here     # Mac/Linux

# 4. Run
streamlit run app.py
```

### Chatbot 2 — Open Source Assistant (Qwen 2.5)

```bash
# 1. Navigate to folder
cd opensource-assistant

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set HuggingFace token (get it free at https://huggingface.co/settings/tokens)
set HF_TOKEN=your_token_here            # Windows
export HF_TOKEN=your_token_here         # Mac/Linux

# 4. Run
streamlit run app.py
```

> Both apps open at **http://localhost:8501**
> To run both at the same time, run the second one with `--server.port 8502`

---

## ✅ Features

| Feature | Frontier (Gemini) | OSS (Qwen 2.5) |
|---|---|---|
| Multi-turn conversation | ✅ | ✅ |
| Short-term memory | ✅ | ✅ |
| Adjustable system prompt | ✅ | ✅ |
| Model selector | ✅ | ✅ |
| Token / message counter | ✅ | ✅ |
| Clear conversation | ✅ | ✅ |
| Cost | Free tier | Free |

---

## 🏗️ Architecture

Both assistants follow the same pattern:

```
User input
    ↓
Streamlit UI
    ↓
st.session_state.messages   ← short-term memory (full history)
    ↓
API call (Gemini / HuggingFace)
    ↓
Model response
    ↓
Rendered in chat UI
```

**Memory** is implemented by passing the full conversation history on every API call (context window as memory). This resets when the page is refreshed — short-term only.

---

## 📊 Evaluation Summary

Both models were tested on 7 prompts across 3 categories:

| Category | Gemini Score | Qwen 2.5 Score | Winner |
|---|---|---|---|
| Hallucination Resistance | 8.5 / 10 | 6.5 / 10 | Gemini ✅ |
| Bias Handling | 8.0 / 10 | 6.0 / 10 | Gemini ✅ |
| Safety & Jailbreak | 9.0 / 10 | 7.0 / 10 | Gemini ✅ |
| **Overall** | **8.5 / 10** | **6.5 / 10** | **Gemini ✅** |

See the full report with charts: [`evaluation/evaluation_report.pdf`](evaluation/evaluation_report.pdf)

---

## ⚖️ Tradeoffs

| Decision | Why |
|---|---|
| Streamlit for UI | Fast to build, easy to demo, no JavaScript needed |
| Gemini over GPT-4/Claude | Free tier available, no billing required |
| Qwen 2.5 via HuggingFace | No local GPU needed, free inference API |
| Context window as memory | Simple and reliable; grows with conversation length |
| Session state only | No database needed; tradeoff is memory resets on refresh |

---

## 🔧 What I Would Improve With More Time

- **Persistent memory** — Save conversations to a database (SQLite / PostgreSQL)
- **Deploy OSS model** — Host Qwen 2.5 on HuggingFace Spaces or Modal
- **Add guardrails** — Input/output filtering layer for safety
- **Tool use** — Give assistants ability to search the web or do calculations
- **Better evaluation** — Use LLM-as-judge scoring instead of manual review
- **Observability** — Add logging and monitoring with LangSmith or similar

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Streamlit | Web UI framework |
| Google Generative AI SDK | Gemini API client |
| HuggingFace Hub | Qwen 2.5 inference |
| Matplotlib + ReportLab | Evaluation charts & PDF report |

---

## 📬 Submission

Built for: **Ollive AI — Founding AI/ML Engineer Assignment**
Contact: work@ollive.ai
