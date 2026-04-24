# ============================================================
# File: brain.py
# JARVIS PRO MAX - Main Intelligence Engine
# ============================================================

from commands import execute_command
from memory import remember_message, get_last_messages
from datetime import datetime
import random

# ============================================================
# Motivation Replies
# ============================================================

MOTIVATION = [
    "Warrior mode activated.",
    "One disciplined day changes everything.",
    "You are building a future most people avoid.",
    "Stay sharp. Stay dangerous.",
    "Consistency creates kings."
]

# ============================================================
# Detect Intent
# ============================================================

def detect_intent(text: str):
    t = text.lower()

    if any(x in t for x in ["hi", "hello", "hey"]):
        return "greet"

    if any(x in t for x in ["motivate", "motivation"]):
        return "motivate"

    if any(x in t for x in ["wallet", "money", "cash", "balance"]):
        return "wallet"

    if any(x in t for x in ["study", "topic", "syllabus", "exam"]):
        return "study"

    if any(x in t for x in ["habit", "routine", "streak"]):
        return "habits"

    if any(x in t for x in ["dashboard", "report", "summary"]):
        return "dashboard"

    if any(x in t for x in ["add", "delete", "update", "mark", "open"]):
        return "command"

    return "general"

# ============================================================
# Smart Reply Engine
# ============================================================

def normal_reply(intent, username, message):
    
    if intent == "greet":
        return f"Hello {username}. JARVIS online and ready."

    if intent == "motivate":
        return random.choice(MOTIVATION)

    if intent == "wallet":
        return "Finance mode ready. Wealth begins with tracking."

    if intent == "study":
        return "Study systems online. Attack the highest weightage topic first."

    if intent == "habits":
        return "Habits define identity. Protect your streak."

    if intent == "dashboard":
        return "Dashboard is your command center. Review progress daily."

    return f"I understood your message: {message}"

# ============================================================
# Main Processor
# ============================================================

def process_message(message, username, page, user_id):

    # Save memory
    remember_message(user_id, message)

    # Detect intent
    intent = detect_intent(message)

    # If command
    if intent == "command":
        result = execute_command(message, page)

        return {
            "intent": "command",
            "reply": result["reply"],
            "action": result["action"]
        }

    # Normal AI reply
    reply = normal_reply(intent, username, message)

    return {
        "intent": intent,
        "reply": reply,
        "action": None
    }