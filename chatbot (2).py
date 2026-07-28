"""
Rule-based chatbot logic module.
Handles all response generation using if-else decision trees.
"""

import random
from datetime import datetime


def get_response(user_input: str) -> str:
    """
    Process user input and return an appropriate response.
    Uses rule-based if-else logic to match patterns and generate replies.
    """
    text = user_input.lower().strip()

    # --- Greetings ---
    greetings = ["hello", "hi", "hey", "howdy", "greetings", "what's up", "sup", "yo"]
    if any(word in text for word in greetings):
        hour = datetime.now().hour
        if hour < 12:
            time_greet = "Good morning"
        elif hour < 17:
            time_greet = "Good afternoon"
        else:
            time_greet = "Good evening"
        options = [
            f"{time_greet}! How can I help you today?",
            f"Hey there! {time_greet}! What's on your mind?",
            f"{time_greet}! Great to see you. What can I do for you?",
        ]
        return random.choice(options)

    # --- Farewells / Exit commands ---
    farewells = ["bye", "goodbye", "quit", "exit", "see you", "later", "farewell", "cya", "take care"]
    if any(word in text for word in farewells):
        options = [
            "Goodbye! Have a wonderful day! 👋",
            "See you later! Take care!",
            "Farewell! Come back anytime. 😊",
        ]
        return random.choice(options) + " [EXIT]"

    # --- How are you ---
    if any(phrase in text for phrase in ["how are you", "how do you do", "how's it going", "you okay", "you good"]):
        return "I'm just a bot, but I'm running perfectly! Thanks for asking. 😊 How are YOU doing?"

    # --- Name queries ---
    if any(phrase in text for phrase in ["your name", "who are you", "what are you", "call you"]):
        return "I'm RuleBot 🤖 — a simple rule-based chatbot built with Python and Streamlit!"

    # --- What can you do ---
    if any(phrase in text for phrase in ["what can you do", "help", "capabilities", "features", "commands"]):
        return (
            "Here's what I can chat about:\n\n"
            "• 👋 **Greetings** — say hi, hello, hey\n"
            "• 😊 **Mood check** — ask how I'm doing\n"
            "• ℹ️ **About me** — ask who I am\n"
            "• 🕐 **Time & Date** — ask what time or date it is\n"
            "• 😂 **Jokes** — ask me to tell a joke\n"
            "• 🌤️ **Weather** — ask about the weather\n"
            "• 🧮 **Math** — ask simple math questions\n"
            "• 👋 **Farewell** — say bye, quit, or exit"
        )

    # --- Time ---
    if any(word in text for word in ["time", "clock", "hour"]):
        now = datetime.now().strftime("%I:%M %p")
        return f"The current time is **{now}**. ⏰"

    # --- Date ---
    if any(word in text for word in ["date", "today", "day", "month", "year"]):
        today = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is **{today}**. 📅"

    # --- Jokes ---
    if any(word in text for word in ["joke", "funny", "laugh", "humor"]):
        jokes = [
            "Why don't scientists trust atoms?\nBecause they make up everything! 😄",
            "Why did the computer go to the doctor?\nIt had a virus! 🖥️😷",
            "What do you call a fake noodle?\nAn impasta! 🍝😂",
            "Why can't your nose be 12 inches long?\nBecause then it would be a foot! 👃",
            "What do you get when you cross a snowman and a vampire?\nFrostbite! 🧛❄️",
        ]
        return random.choice(jokes)

    # --- Weather (simulated) ---
    if any(word in text for word in ["weather", "temperature", "rain", "sunny", "forecast"]):
        return (
            "I'm not connected to real-time weather data, but I'd suggest checking "
            "your local weather app or [weather.com](https://weather.com) for accurate forecasts! 🌤️"
        )

    # --- Math ---
    if any(word in text for word in ["calculate", "math", "plus", "minus", "multiply", "divide", "add", "subtract"]):
        return (
            "I can do basic math! Try typing an expression like:\n"
            "`2 + 3`, `10 - 4`, `5 * 6`, or `20 / 4`\n\n"
            "*(I'll evaluate simple arithmetic directly!)*"
        )

    # --- Try evaluating simple arithmetic ---
    import re
    if re.fullmatch(r"[\d\s\+\-\*\/\.\(\)]+", text):
        try:
            result = eval(text, {"__builtins__": {}})
            return f"🧮 The answer is **{result}**"
        except Exception:
            pass

    # --- Positive sentiments ---
    if any(word in text for word in ["thanks", "thank you", "thx", "appreciate", "great", "awesome", "cool"]):
        return "You're very welcome! 😊 Is there anything else I can help with?"

    # --- Negative / frustration ---
    if any(word in text for word in ["bad", "stupid", "useless", "hate", "terrible", "worst"]):
        return "I'm sorry you feel that way. 😔 I'm still learning! Is there something specific I can do better?"

    # --- Default fallback ---
    fallbacks = [
        "Hmm, I'm not sure how to respond to that. Try asking for **help** to see what I can do!",
        "I didn't quite catch that. Type **help** to see my capabilities! 🤔",
        "That's outside my rule book for now. Ask me about jokes, time, or type **help**! 😅",
    ]
    return random.choice(fallbacks)


def is_exit_response(response: str) -> bool:
    """Check if the bot's response signals an exit."""
    return "[EXIT]" in response


def clean_response(response: str) -> str:
    """Remove internal markers from the response before display."""
    return response.replace("[EXIT]", "").strip()
