from __future__ import annotations

import os
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title="THANOS | MATANGI 6-Model Orchestrator", version="0.1.0")

PROVIDERS = {
    "claude": {"label": "Claude", "env": "ANTHROPIC_API_KEY", "role": "software engineering"},
    "gpt": {"label": "GPT", "env": "OPENAI_API_KEY", "role": "reasoning and planning"},
    "grok": {"label": "Grok", "env": "XAI_API_KEY", "role": "alternative analysis"},
    "gemini": {"label": "Gemini", "env": "GOOGLE_API_KEY", "role": "multimodal and long context"},
    "deepseek": {"label": "DeepSeek", "env": "DEEPSEEK_API_KEY", "role": "technical reasoning"},
    "kimi": {"label": "Kimi", "env": "MOONSHOT_API_KEY", "role": "long-document analysis"},
}

class TaskRequest(BaseModel):
    task: str = Field(min_length=1, max_length=20000)
    provider: Literal["claude", "gpt", "grok", "gemini", "deepseek", "kimi"]
    review_with: Literal["claude", "gpt", "grok", "gemini", "deepseek", "kimi"] | None = None

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "thanos", "version": app.version}

@app.get("/api/providers")
def providers() -> dict:
    return {
        key: {"name": value["label"], "role": value["role"], "configured": bool(os.getenv(value["env"]))}
        for key, value in PROVIDERS.items()
    }

@app.post("/api/tasks/preview")
def preview_task(request: TaskRequest, x_thanos_key: str | None = Header(default=None)) -> dict:
    expected = os.getenv("THANOS_API_KEY")
    if expected and x_thanos_key != expected:
        raise HTTPException(status_code=401, detail="Invalid THANOS API key")
    primary = PROVIDERS[request.provider]
    reviewer = PROVIDERS[request.review_with] if request.review_with else None
    return {
        "status": "preview_only",
        "primary": {"provider": request.provider, "name": primary["label"], "configured": bool(os.getenv(primary["env"]))},
        "reviewer": ({"provider": request.review_with, "name": reviewer["label"], "configured": bool(os.getenv(reviewer["env"]))} if reviewer else None),
        "message": "Routing plan created. Model execution is not enabled in this scaffold.",
    }

app.mount("/", StaticFiles(directory="web", html=True), name="dashboard")
