from fastapi.testclient import TestClient

from thanos.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_six_providers_are_listed(monkeypatch):
    for key in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "XAI_API_KEY", "GOOGLE_API_KEY", "DEEPSEEK_API_KEY", "MOONSHOT_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    response = client.get("/api/providers")
    assert response.status_code == 200
    assert set(response.json()) == {"claude", "gpt", "grok", "gemini", "deepseek", "kimi"}

def test_task_preview_does_not_claim_execution(monkeypatch):
    monkeypatch.delenv("THANOS_API_KEY", raising=False)
    response = client.post("/api/tasks/preview", json={"task": "Plan a web app", "provider": "gpt", "review_with": "claude"})
    assert response.status_code == 200
    assert response.json()["status"] == "preview_only"
