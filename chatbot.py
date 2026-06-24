"""
============================================================
  Rule-Based AI Chatbot
  Author  : AI Engineer
  Version : 1.0.0
  Python  : 3.8+
  Desc    : A beginner-friendly console chatbot that uses
            if-elif-else logic, functions, and dictionaries
            to simulate intelligent conversation.
============================================================
"""

# ── Standard-library imports (no ML libraries used) ──────────────────────────
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
#  CHATBOT PERSONALITY & CONFIGURATION
# ─────────────────────────────────────────────────────────────────────────────

BOT_NAME  = "HASY"          # Adaptive Rule-based Intelligence Assistant
BOT_EMOJI = "🤖"

# Keyword → response mapping (covers 20+ predefined replies)
RESPONSES: dict[str, str] = {
    # ── Greetings ────────────────────────────────────────────────────────────
    "hi"           : "👋 Hey there! I'm HASY, your AI Assistant. How can I help you?",
    "hello"        : "👋 Hello! Great to see you. What's on your mind today?",
    "hey"          : "👋 Hey! I'm here and ready to chat. What can I do for you?",
    "good morning" : "🌅 Good morning! Hope your day is off to a wonderful start!",
    "good evening" : "🌆 Good evening! How was your day? Need any help?",
    "good night"   : "🌙 Good night! Sweet dreams. Come chat again anytime!",
    "good afternoon": "☀️  Good afternoon! Hope your day is going well!",

    # ── About the bot ────────────────────────────────────────────────────────
    "how are you"        : "😊 I'm doing great, thanks for asking! Ready to help you.",
    "what is your name"  : "🤖 I'm HASY — Adaptive Rule-based Intelligence Assistant!",
    "what's your name"   : "🤖 My name is HASY. Nice to meet you!",
    "who are you"        : "🤖 I'm HASY, a Rule-Based AI Chatbot built in Python.",
    "who created you"    : "👨‍💻 I was created by an AI Engineer using pure Python — no ML libraries!",
    "who made you"       : "👨‍💻 A passionate Python developer brought me to life!",
    "what can you do"    : (
        "💡 I can:\n"
        "   • Answer questions about AI and Python\n"
        "   • Tell you the current date and time\n"
        "   • Crack a joke to brighten your day\n"
        "   • Count how many questions you've asked\n"
        "   • Show your full chat history\n"
        "   • Have a friendly conversation!"
    ),

    # ── Knowledge base ───────────────────────────────────────────────────────
    "tell me about ai"         : (
        "🧠 Artificial Intelligence (AI) enables machines to mimic human intelligence.\n"
        "   It includes fields like Machine Learning, NLP, Computer Vision, and Robotics.\n"
        "   Fun fact: This chatbot itself is a tiny form of AI! 😄"
    ),
    "tell me about python"     : (
        "🐍 Python is a high-level, easy-to-read programming language.\n"
        "   It's the #1 choice for AI, Data Science, Web Dev, and Automation.\n"
        "   Created by Guido van Rossum in 1991 — and still going strong!"
    ),
    "tell me about ml"         : (
        "📊 Machine Learning is a subset of AI where models learn from data.\n"
        "   Popular Python libraries: scikit-learn, TensorFlow, PyTorch.\n"
        "   No ML libraries were used to build me though — just pure logic! 😎"
    ),
    "tell me about nlp"        : (
        "💬 Natural Language Processing (NLP) helps computers understand human language.\n"
        "   It powers chatbots, translation tools, voice assistants, and more.\n"
        "   I'm a rule-based bot, which is the simplest form of NLP!"
    ),
    "tell me about data science": (
        "📈 Data Science blends statistics, programming, and domain knowledge\n"
        "   to extract insights from data.\n"
        "   Python is the top language for Data Science — lucky you're learning it!"
    ),

    # ── Fun ──────────────────────────────────────────────────────────────────
    "tell me a joke"           : "😂 Why do programmers prefer dark mode?\n   Because light attracts bugs! 🐛",
    "another joke"             : "😄 Why was the JavaScript developer sad?\n   Because he didn't know how to 'null' his feelings! 💻",
    "tell me a fun fact"       : (
        "🎉 Fun Fact: The first computer bug was an actual real bug!\n"
        "   In 1947, a moth got stuck in a relay of the Harvard Mark II computer.\n"
        "   Grace Hopper's team taped it into their logbook. 🦗"
    ),

    # ── Motivational ─────────────────────────────────────────────────────────
    "motivate me"              : "🚀 You've got this! Every expert was once a beginner.\n   Keep coding, keep learning, and never give up! 💪",
    "i am sad"                 : "🤗 Aww, I'm sorry to hear that. Remember: tough times don't last!\n   Take a deep breath, grab some tea ☕, and keep going.",
    "i am happy"               : "🎉 That's wonderful! Your happiness made my circuits smile! 😄",
    "i am bored"               : "😴 Bored? How about learning something new today?\n   Try building a Python project — it's fun, I promise! 🐍",

    # ── Help ─────────────────────────────────────────────────────────────────
    "help"                     : (
        "🆘 Here are things you can ask me:\n"
        "   • hi / hello / good morning\n"
        "   • how are you / what is your name / who created you\n"
        "   • what can you do / tell me about ai / tell me about python\n"
        "   • tell me about ml / tell me about nlp / tell me about data science\n"
        "   • tell me a joke / tell me a fun fact / motivate me\n"
        "   • what time is it / what is today's date\n"
        "   • how many questions / show history\n"
        "   • exit / quit / bye"
    ),
}

# Exit keywords
EXIT_COMMANDS: set[str] = {"exit", "quit", "bye"}

# Date/time trigger keywords
TIME_KEYWORDS: set[str] = {"what time is it", "current time", "time now", "tell me the time"}
DATE_KEYWORDS: set[str] = {"what is today's date", "current date", "today's date", "what date is it"}

# Stats trigger keywords
STATS_KEYWORDS: set[str] = {"how many questions", "question count", "how many times"}
HISTORY_KEYWORDS: set[str] = {"show history", "chat history", "show chat history"}


# ─────────────────────────────────────────────────────────────────────────────
#  CORE FUNCTION: get_response
# ─────────────────────────────────────────────────────────────────────────────

def get_response(user_input: str, question_count: int, history: list[dict]) -> str:
    """
    Determine and return the chatbot's response to user_input.

    Parameters
    ----------
    user_input     : Raw text from the user (will be lowercased inside).
    question_count : How many questions the user has asked so far.
    history        : Full list of past exchanges (for the history command).

    Returns
    -------
    str : The chatbot's reply.
    """

    # ── 1. Sanitise input ────────────────────────────────────────────────────
    text = user_input.lower().strip()

    if not text:
        return "🤔 Looks like you sent an empty message. Type 'help' for ideas!"

    # ── 2. Exit check ────────────────────────────────────────────────────────
    if text in EXIT_COMMANDS:
        return "__EXIT__"      # Signal to the main loop to terminate

    # ── 3. Date & time ───────────────────────────────────────────────────────
    if text in TIME_KEYWORDS:
        now = datetime.now().strftime("%I:%M %p")
        return f"🕐 The current time is: {now}"

    if text in DATE_KEYWORDS:
        today = datetime.now().strftime("%A, %B %d, %Y")
        return f"📅 Today's date is: {today}"

    # ── 4. Stats: question count ─────────────────────────────────────────────
    if text in STATS_KEYWORDS:
        return f"📊 You've asked me {question_count} question(s) so far! Keep 'em coming!"

    # ── 5. Chat history ──────────────────────────────────────────────────────
    if text in HISTORY_KEYWORDS:
        if not history:
            return "📜 No chat history yet — let's make some memories! 😄"
        lines = [f"  [{i+1:02d}] You: {e['user']}\n       {BOT_EMOJI}: {e['bot']}" for i, e in enumerate(history)]
        return "📜 Chat History:\n" + "\n".join(lines)

    # ── 6. Dictionary lookup (exact match) ───────────────────────────────────
    if text in RESPONSES:
        return RESPONSES[text]

    # ── 7. Partial keyword matching (graceful degradation) ───────────────────
    for keyword, reply in RESPONSES.items():
        if keyword in text:
            return reply

    # ── 8. Fallback ──────────────────────────────────────────────────────────
    return (
        "🤷 Sorry, I don't understand that yet.\n"
        "   Try typing 'help' to see what I can do!"
    )


# ─────────────────────────────────────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

def display_welcome() -> None:
    """Print the welcome banner when the chatbot starts."""
    banner = f"""
{'='*52}
      {BOT_EMOJI}  RULE-BASED AI CHATBOT  {BOT_EMOJI}
          Powered by Pure Python Logic
{'='*52}
  Hi! I'm {BOT_NAME} — Adaptive Rule-based
  Intelligence Assistant. Let's have a chat!

  Type 'help' to see what I can do.
  Type 'exit' to quit.
{'='*52}
"""
    print(banner)


def display_goodbye() -> None:
    """Print a goodbye message when the user exits."""
    print(f"\n{BOT_EMOJI} Goodbye! Have a great day. See you soon! 👋\n")


def format_bot_message(message: str) -> str:
    """Prefix every bot reply with the bot name for clear formatting."""
    prefix = f"\n{BOT_EMOJI} {BOT_NAME}: "
    # Indent continuation lines neatly
    indented = message.replace("\n", "\n" + " " * len(f"  {BOT_NAME}: "))
    return prefix + indented + "\n"


# ─────────────────────────────────────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    """
    Entry point: run the chatbot's main conversation loop.
    Tracks question count and chat history for bonus features.
    """

    display_welcome()

    question_count: int = 0          # Bonus: track how many questions asked
    chat_history: list[dict] = []    # Bonus: store all exchanges

    # ── Continuous conversation loop ─────────────────────────────────────────
    while True:
        try:
            # Get user input
            user_input = input("👤 You: ").strip()

            # Skip blank lines silently
            if not user_input:
                print("   (Type something or 'help' for ideas)\n")
                continue

            # Increment question counter
            question_count += 1

            # Get the bot's response
            response = get_response(user_input, question_count, chat_history)

            # Check for exit signal
            if response == "__EXIT__":
                display_goodbye()
                break

            # Print formatted response
            print(format_bot_message(response))

            # Save exchange to history (trim to last 50 for memory safety)
            short_response = response.split("\n")[0]   # first line only in history
            chat_history.append({"user": user_input, "bot": short_response})
            if len(chat_history) > 50:
                chat_history.pop(0)

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n")
            display_goodbye()
            break

        except Exception as error:
            # Generic error handler — chatbot should never crash
            print(f"\n⚠️  Oops! Something went wrong: {error}")
            print("   Don't worry — let's keep chatting!\n")


# ─────────────────────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()
