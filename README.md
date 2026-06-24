# 🤖 Rule-Based AI Chatbot (ARIA)

> **Adaptive Rule-based Intelligence Assistant** — A beginner-friendly Python chatbot
> built entirely with `if-elif-else` logic, functions, and dictionaries.
> No machine learning. No external libraries. Just pure Python.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [How to Run](#-how-to-run)
- [Sample Conversation](#-sample-conversation)
- [Code Architecture](#-code-architecture)
- [How It Works — Step by Step](#-how-it-works--step-by-step)
- [Supported Commands](#-supported-commands)
- [Future Improvements](#-future-improvements)
- [Learning Outcomes](#-learning-outcomes)

---

## 🎯 Project Overview

This project is a **console-based Rule-Based AI Chatbot** built as an internship project to
demonstrate core Artificial Intelligence fundamentals without any machine learning libraries.

| Property | Value |
|---|---|
| Language | Python 3.8+ |
| Libraries | `datetime` (stdlib only) |
| Interface | Console / Terminal |
| Paradigm | Rule-Based AI |
| Difficulty | Beginner–Intermediate |

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 Greetings | Responds to hi, hello, hey, good morning, good evening, etc. |
| 🧠 Knowledge | Explains AI, Python, ML, NLP, and Data Science |
| 😂 Jokes | Tells programmer jokes on demand |
| 🕐 Date & Time | Reports current date and time using `datetime` |
| 📊 Question Counter | Tracks how many questions you've asked |
| 📜 Chat History | Displays the full conversation so far |
| 💪 Motivation | Sends motivational messages |
| 🆘 Help Menu | Lists all available commands |
| ⌨️ Partial Matching | Understands partial phrases (e.g. "ai" matches "tell me about ai") |
| 🛡️ Error Handling | Graceful handling of empty input and unexpected errors |
| 👋 Clean Exit | Exits cleanly on `exit`, `quit`, `bye`, or `Ctrl+C` |

---

## 📁 Project Structure

```
rule_based_chatbot/
│
├── chatbot.py          ← Main chatbot source code
├── requirements.txt    ← No external dependencies
└── README.md           ← This documentation file
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher installed
- A terminal / command prompt

### Steps

```bash
# 1. Clone or download the project
cd rule_based_chatbot

# 2. (Optional) Check Python version
python --version

# 3. Run the chatbot
python chatbot.py
```

No `pip install` is needed — the project uses only Python's built-in `datetime` module.

---

## 💻 Sample Conversation

```
====================================================
      🤖  RULE-BASED AI CHATBOT  🤖
          Powered by Pure Python Logic
====================================================
  Hi! I'm ARIA — Adaptive Rule-based
  Intelligence Assistant. Let's have a chat!

  Type 'help' to see what I can do.
  Type 'exit' to quit.
====================================================

👤 You: hello

🤖 ARIA: 👋 Hello! Great to see you. What's on your mind today?

👤 You: what is your name

🤖 ARIA: 🤖 My name is ARIA. Nice to meet you!

👤 You: tell me about python

🤖 ARIA: 🐍 Python is a high-level, easy-to-read programming language.
         It's the #1 choice for AI, Data Science, Web Dev, and Automation.
         Created by Guido van Rossum in 1991 — and still going strong!

👤 You: tell me a joke

🤖 ARIA: 😂 Why do programmers prefer dark mode?
         Because light attracts bugs! 🐛

👤 You: what time is it

🤖 ARIA: 🕐 The current time is: 02:45 PM

👤 You: how many questions

🤖 ARIA: 📊 You've asked me 5 question(s) so far! Keep 'em coming!

👤 You: bye

🤖 Goodbye! Have a great day. See you soon! 👋
```

---

## 🏗️ Code Architecture

```
chatbot.py
│
├── CONFIGURATION (top-level constants)
│   ├── BOT_NAME, BOT_EMOJI
│   ├── RESPONSES dict      ← 25+ predefined keyword→reply mappings
│   ├── EXIT_COMMANDS set
│   ├── TIME_KEYWORDS set
│   ├── DATE_KEYWORDS set
│   ├── STATS_KEYWORDS set
│   └── HISTORY_KEYWORDS set
│
├── get_response(user_input, question_count, history)
│   ├── Step 1 — Sanitise input (lowercase + strip)
│   ├── Step 2 — Check for exit keywords
│   ├── Step 3 — Check for date/time keywords
│   ├── Step 4 — Check for stats keywords
│   ├── Step 5 — Check for history keywords
│   ├── Step 6 — Exact match in RESPONSES dict
│   ├── Step 7 — Partial keyword matching (substring scan)
│   └── Step 8 — Fallback "I don't understand" message
│
├── display_welcome()       ← Prints the banner on startup
├── display_goodbye()       ← Prints exit message
├── format_bot_message()    ← Formats replies with name/emoji prefix
│
└── main()
    ├── Calls display_welcome()
    ├── Initialises question_count and chat_history
    └── while True loop
        ├── input() for user message
        ├── Calls get_response()
        ├── Checks for "__EXIT__" signal
        ├── Prints formatted response
        ├── Appends to chat_history
        └── Handles KeyboardInterrupt and exceptions
```

---

## 📖 How It Works — Step by Step

### Step 1 — User types a message
The `input()` function captures whatever the user types.

### Step 2 — Input is cleaned
```python
text = user_input.lower().strip()
```
Converting to lowercase means "Hello", "HELLO", and "hello" all match the same rule.

### Step 3 — Rules are checked in order
`get_response()` runs through a **priority chain**:

1. **Empty input** → politely ask for something
2. **Exit keywords** → return `"__EXIT__"` signal
3. **Time keywords** → fetch `datetime.now()` and format it
4. **Date keywords** → fetch `datetime.now()` and format it
5. **Stats keywords** → report `question_count`
6. **History keywords** → format and return `chat_history`
7. **Exact dict match** → return the value from `RESPONSES`
8. **Partial match** → check if any key is a *substring* of user input
9. **Fallback** → "Sorry, I don't understand"

### Step 4 — Response is printed
`format_bot_message()` adds the bot's name prefix and handles multi-line indentation.

### Step 5 — History is updated
Every exchange is stored as `{"user": ..., "bot": ...}` in a list, capped at 50 entries.

### Step 6 — Loop repeats
The `while True` loop keeps the chatbot alive until an exit signal or `Ctrl+C`.

---

## 📝 Supported Commands

| What You Type | What ARIA Says |
|---|---|
| `hi` / `hello` / `hey` | Greeting response |
| `good morning` / `good evening` | Time-of-day greeting |
| `how are you` | "I'm doing great!" |
| `what is your name` | Bot introduces itself |
| `who created you` | Credits the developer |
| `what can you do` | Lists all capabilities |
| `tell me about ai` | Explains Artificial Intelligence |
| `tell me about python` | Explains Python |
| `tell me about ml` | Explains Machine Learning |
| `tell me about nlp` | Explains NLP |
| `tell me about data science` | Explains Data Science |
| `tell me a joke` | Programmer joke |
| `another joke` | A different joke |
| `tell me a fun fact` | Interesting CS/tech fact |
| `motivate me` | Motivational message |
| `i am sad` | Empathetic response |
| `i am happy` | Celebratory response |
| `i am bored` | Suggests something fun |
| `what time is it` | Current time |
| `what is today's date` | Current date |
| `how many questions` | Your question count |
| `show history` | Full chat history |
| `help` | Full command menu |
| `exit` / `quit` / `bye` | Ends the session |

---

## 🔮 Future Improvements

1. **Add a GUI** — Use `tkinter` or `PyQt5` for a graphical interface
2. **Save chat history** — Write conversations to a `.txt` or `.json` file
3. **Machine Learning upgrade** — Add `scikit-learn` for intent classification
4. **Voice input/output** — Integrate `speech_recognition` and `pyttsx3`
5. **Multi-language support** — Detect and respond in different languages
6. **Sentiment analysis** — Detect happy/sad tone and adapt replies
7. **Plugin system** — Let users add custom response modules
8. **Web interface** — Wrap the bot in a Flask/FastAPI web app
9. **Database backend** — Store sessions in SQLite
10. **API integration** — Connect to weather, news, or trivia APIs

---

## 🎓 Learning Outcomes

By studying this project, you will understand:

- ✅ How rule-based AI systems work
- ✅ How to structure a Python project cleanly
- ✅ How to use dictionaries as a lookup table
- ✅ How to write and call functions
- ✅ How to handle user input safely
- ✅ How to use Python's `datetime` module
- ✅ Error handling with `try-except`
- ✅ PEP-8 coding standards
- ✅ The difference between rule-based AI and ML-based AI

---

## 📄 License

This project is open-source and free to use for educational purposes.

---

*Built with ❤️ and pure Python logic — no ML required!*
