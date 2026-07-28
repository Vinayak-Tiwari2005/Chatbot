"""
Streamlit UI for RuleBot — a simple rule-based chatbot.
Run with: streamlit run app.py
"""

import streamlit as st
from chatbot import get_response, is_exit_response, clean_response

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RuleBot",
    page_icon="🤖",
    layout="centered",
)

# ── Minimal custom CSS ─────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Tight header */
    .block-container { padding-top: 2rem; max-width: 700px; }

    /* Chat bubbles */
    .msg-user {
        background: #2563EB;
        color: #fff;
        padding: 10px 14px;
        border-radius: 16px 16px 4px 16px;
        margin: 4px 0 4px auto;
        max-width: 80%;
        width: fit-content;
        text-align: left;
    }
    .msg-bot {
        background: #F1F5F9;
        color: #1E293B;
        padding: 10px 14px;
        border-radius: 16px 16px 16px 4px;
        margin: 4px auto 4px 0;
        max-width: 80%;
        width: fit-content;
    }
    .chat-wrapper {
        display: flex;
        flex-direction: column;
        gap: 4px;
        padding: 12px 0;
    }
    .label-user { text-align: right; font-size: 11px; color: #94A3B8; margin-bottom: 2px; }
    .label-bot  { text-align: left;  font-size: 11px; color: #94A3B8; margin-bottom: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "bot", "text": "👋 Hi! I'm **ChatBot**. Type something to get started, or say `help` to see what I can do."}
    ]
if "ended" not in st.session_state:
    st.session_state.ended = False

# ── Header ─────────────────────────────────────────────────────────────────────
st.title("🤖 ChatBot")
# st.caption("A simple rule-based chatbot · Python + Streamlit")
st.divider()

# ── Chat history ───────────────────────────────────────────────────────────────
chat_html = '<div class="chat-wrapper">'
for msg in st.session_state.messages:
    if msg["role"] == "user":
        chat_html += f'<div class="label-user">You</div><div class="msg-user">{msg["text"]}</div>'
    else:
        chat_html += f'<div class="label-bot">RuleBot</div><div class="msg-bot">{msg["text"]}</div>'
chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

# ── Input area ─────────────────────────────────────────────────────────────────
if st.session_state.ended:
    st.info("Session ended. Refresh the page to start a new conversation.")
else:
    with st.form("chat_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        with col1:
            user_input = st.text_input(
                "Message",
                placeholder="Type a message…",
                label_visibility="collapsed",
            )
        with col2:
            submitted = st.form_submit_button("Send", use_container_width=True)

    if submitted and user_input.strip():
        # Add user message
        st.session_state.messages.append({"role": "user", "text": user_input.strip()})

        # Get bot response
        raw = get_response(user_input.strip())
        reply = clean_response(raw)

        st.session_state.messages.append({"role": "bot", "text": reply})

        if is_exit_response(raw):
            st.session_state.ended = True

        st.rerun()

# ── Footer ─────────────────────────────────────────────────────────────────────
st.divider()
st.caption("💡 Try: `hello` · `tell me a joke` · `what time is it` · `help` · `bye`")

if st.button("🗑️ Clear chat", use_container_width=False):
    st.session_state.messages = [
        {"role": "bot", "text": "Chat cleared! Start fresh. 😊"}
    ]
    st.session_state.ended = False
    st.rerun()
