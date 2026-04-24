# ============================================================
# JARVIS PRO MAX
# File: app.py
# Main FastAPI entrypoint for REBUILT AI Backend
# ============================================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import uvicorn

# Internal modules
from brain import process_message
from memory import boot_memory

# ============================================================
# APP CONFIG
# ============================================================

app = FastAPI(
    title="JARVIS PRO MAX",
    description="AI Brain for REBUILT",
    version="1.0.0"
)

# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# REQUEST MODELS
# ============================================================

class ChatRequest(BaseModel):
    message: str
    username: str = "Warrior"
    page: str = "dashboard"
    user_id: str = "guest"

# ============================================================
# STARTUP
# ============================================================

@app.on_event("startup")
def startup_event():
    boot_memory()
    print("JARVIS PRO MAX ONLINE")

# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():
    return {
        "status": "online",
        "ai": "JARVIS PRO MAX",
        "time": str(datetime.now())
    }

# ============================================================
# HEALTH
# ============================================================

@app.get("/health")
def health():
    return {
        "ok": True,
        "server": "healthy",
        "time": str(datetime.now())
    }

# ============================================================
# MAIN CHAT ENDPOINT
# ============================================================

@app.post("/chat")
def chat(req: ChatRequest):

    text = req.message.strip()

    if not text:
        return {
            "success": False,
            "reply": "Say something.",
            "action": None
        }

    result = process_message(
        message=text,
        username=req.username,
        page=req.page,
        user_id=req.user_id
    )

    return {
        "success": True,
        "reply": result.get("reply"),
        "intent": result.get("intent"),
        "action": result.get("action"),
        "meta": {
            "page": req.page,
            "time": str(datetime.now())
        }
    }

# ============================================================
# QUICK COMMAND ENDPOINT
# ============================================================

@app.get("/ping")
def ping():
    return {
        "reply": "JARVIS listening."
    }

# ============================================================
# MEMORY STATUS
# ============================================================

@app.get("/memory")
def memory_status():
    from memory import memory_size

    return {
        "entries": memory_size(),
        "status": "active"
    }

# ============================================================
# RUN LOCAL
# ============================================================

if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )