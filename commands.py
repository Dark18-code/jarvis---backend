# ============================================================
# File: commands.py
# JARVIS PRO MAX - Website Command Engine
# Converts natural language into frontend actions
# ============================================================

import re

# ============================================================
# Helpers
# ============================================================

def extract_amount(text: str):
    nums = re.findall(r"\d+(?:\.\d+)?", text)
    if nums:
        return float(nums[0])
    return 0


def clean(text: str):
    return text.lower().strip()


# ============================================================
# Main Command Executor
# ============================================================

def execute_command(message: str, page: str = "dashboard"):
    msg = clean(message)

    # --------------------------------------------------------
    # OPEN MODULE COMMANDS
    # --------------------------------------------------------
    if "open dashboard" in msg:
        return {
            "reply": "Opening dashboard.",
            "action": {
                "type": "navigate",
                "page": "dashboard.html"
            }
        }

    if "open wallet" in msg:
        return {
            "reply": "Opening wallet.",
            "action": {
                "type": "navigate",
                "page": "wallet.html"
            }
        }

    if "open study" in msg:
        return {
            "reply": "Opening study tracker.",
            "action": {
                "type": "navigate",
                "page": "study.html"
            }
        }

    if "open habits" in msg:
        return {
            "reply": "Opening habits tracker.",
            "action": {
                "type": "navigate",
                "page": "habits.html"
            }
        }

    if "open reports" in msg:
        return {
            "reply": "Opening reports.",
            "action": {
                "type": "navigate",
                "page": "reports.html"
            }
        }

    if "open profile" in msg:
        return {
            "reply": "Opening profile.",
            "action": {
                "type": "navigate",
                "page": "profile.html"
            }
        }

    # --------------------------------------------------------
    # WALLET COMMANDS
    # --------------------------------------------------------
    if "add cash" in msg:
        amt = extract_amount(msg)

        return {
            "reply": f"Adding ₹{amt:.2f} to cash.",
            "action": {
                "type": "wallet_add_cash",
                "amount": amt
            }
        }

    if "set cash" in msg:
        amt = extract_amount(msg)

        return {
            "reply": f"Setting cash to ₹{amt:.2f}.",
            "action": {
                "type": "wallet_set_cash",
                "amount": amt
            }
        }

    # --------------------------------------------------------
    # STUDY COMMANDS
    # --------------------------------------------------------
    if "mark topic done" in msg or "complete topic" in msg:
        return {
            "reply": "Marking selected topic complete.",
            "action": {
                "type": "study_mark_done"
            }
        }

    if "open next topic" in msg:
        return {
            "reply": "Finding next pending topic.",
            "action": {
                "type": "study_next_topic"
            }
        }

    # --------------------------------------------------------
    # HABIT COMMANDS
    # --------------------------------------------------------
    if "check in habits" in msg or "complete habits" in msg:
        return {
            "reply": "Opening habits check-in.",
            "action": {
                "type": "navigate",
                "page": "habits.html"
            }
        }

    # --------------------------------------------------------
    # PROFILE COMMANDS
    # --------------------------------------------------------
    if "logout" in msg or "sign out" in msg:
        return {
            "reply": "Signing you out.",
            "action": {
                "type": "logout"
            }
        }

    # --------------------------------------------------------
    # UI COMMANDS
    # --------------------------------------------------------
    if "scroll top" in msg:
        return {
            "reply": "Returning to top.",
            "action": {
                "type": "scroll_top"
            }
        }

    if "refresh page" in msg:
        return {
            "reply": "Refreshing page.",
            "action": {
                "type": "reload"
            }
        }

    # --------------------------------------------------------
    # FALLBACK
    # --------------------------------------------------------
    return {
        "reply": "Command recognized but needs more detail.",
        "action": None
    }