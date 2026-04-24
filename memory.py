# ============================================================
# File: memory.py
# JARVIS PRO MAX - Memory Engine
# Stores lightweight user conversation memory
# ============================================================

from datetime import datetime

# ------------------------------------------------------------
# In-memory store
# Format:
# {
#   "user_id": [
#       {"message": "...", "time": "..."}
#   ]
# }
# ------------------------------------------------------------

MEMORY_DB = {}

MAX_HISTORY_PER_USER = 25


# ------------------------------------------------------------
# Boot Memory
# ------------------------------------------------------------

def boot_memory():
    global MEMORY_DB
    MEMORY_DB = {}
    print("Memory engine loaded.")


# ------------------------------------------------------------
# Remember Message
# ------------------------------------------------------------

def remember_message(user_id: str, message: str):
    global MEMORY_DB

    if not user_id:
        user_id = "guest"

    if user_id not in MEMORY_DB:
        MEMORY_DB[user_id] = []

    MEMORY_DB[user_id].append({
        "message": message,
        "time": str(datetime.now())
    })

    # keep only latest messages
    if len(MEMORY_DB[user_id]) > MAX_HISTORY_PER_USER:
        MEMORY_DB[user_id] = MEMORY_DB[user_id][-MAX_HISTORY_PER_USER:]


# ------------------------------------------------------------
# Get Last Messages
# ------------------------------------------------------------

def get_last_messages(user_id: str, limit: int = 5):
    if not user_id:
        user_id = "guest"

    if user_id not in MEMORY_DB:
        return []

    return MEMORY_DB[user_id][-limit:]


# ------------------------------------------------------------
# Clear One User Memory
# ------------------------------------------------------------

def clear_user_memory(user_id: str):
    global MEMORY_DB

    if user_id in MEMORY_DB:
        del MEMORY_DB[user_id]

    return True


# ------------------------------------------------------------
# Full Memory Size
# ------------------------------------------------------------

def memory_size():
    total = 0

    for user in MEMORY_DB:
        total += len(MEMORY_DB[user])

    return total


# ------------------------------------------------------------
# User Memory Size
# ------------------------------------------------------------

def user_memory_size(user_id: str):
    if user_id not in MEMORY_DB:
        return 0

    return len(MEMORY_DB[user_id])


# ------------------------------------------------------------
# Debug Snapshot
# ------------------------------------------------------------

def memory_snapshot():
    return MEMORY_DB