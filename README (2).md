# 🤖  Rule-Based Chatbot

A simple rule-based chatbot built with **Python** and **Streamlit**. No ML or AI models — just clean if-else logic to demonstrate core programming and decision-making concepts.

---

## 📁 Project Structure

```
├── chatbot.py   # Core chatbot logic (rule engine)
├── app.py       # Streamlit web UI
└── README.md    # This file
```

---

## 🚀 Quick Start

### 1. Install dependencies

```bash
pip install streamlit
```

### 2. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501` in your browser.

---

## 💬 What RuleBot Can Do

| Input Examples | Response Type |
|---|---|
| `hello`, `hi`, `hey` | Time-aware greeting |
| `how are you` | Status reply |
| `who are you` | Bot identity |
| `help` | Lists all capabilities |
| `tell me a joke` | Random joke |
| `what time is it` | Current local time |
| `what's today's date` | Current date |
| `2 + 3`, `10 * 5` | Arithmetic evaluation |
| `bye`, `exit`, `quit` | Graceful farewell + ends session |

---

## 🧠 Key Concepts Demonstrated

- **Control flow** — `if / elif / else` chains for decision logic
- **String matching** — `in` operator to detect keywords in user input
- **Safe `eval`**  — restricted arithmetic evaluation with no builtins
- **Session state** — Streamlit's `st.session_state` for conversation history
- **Continuous loop simulation** — Streamlit reruns act as the loop; `app.py` keeps the chat alive until the user says bye
- **Modular design** — logic separated from UI into `chatbot.py`

---

## 🔧 How the Rule Engine Works (`chatbot.py`)

```python
def get_response(user_input: str) -> str:
    text = user_input.lower().strip()   # normalise

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help?"

    elif any(word in text for word in ["bye", "exit"]):
        return "Goodbye! [EXIT]"        # [EXIT] signals end-of-session

    # ... more rules ...

    else:
        return "I didn't understand that. Try 'help'."
```

Rules are checked **top-to-bottom**; the first match wins.

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web UI framework |
| `random` | Pick varied responses |
| `datetime` | Time-aware greetings & time/date queries |
| `re` | Detect arithmetic expressions |

All are part of the Python standard library except `streamlit`.

---

## 📝 Extending the Bot

To add a new rule, open `chatbot.py` and insert a new `if` block inside `get_response()`:

```python
if any(word in text for word in ["pizza", "food", "hungry"]):
    return "I love pizza! 🍕 (Not that I can eat it…)"
```

Place it **before** the fallback `else` block at the bottom.

---

