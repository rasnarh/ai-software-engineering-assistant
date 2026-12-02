"""
Tests for AI and Demo response modes.

This test simulates Ollama being unavailable.
It does not stop or change the real Ollama service.
"""

from fastapi.testclient import TestClient

import main


# Use the FastAPI application without opening a browser.
client = TestClient(main.app)


def test_chat_uses_demo_mode_when_ollama_is_unavailable(monkeypatch):
    """
    Verify that the API safely falls back to Demo mode
    when the local Ollama service cannot be reached.
    """

    async def fake_ollama_agent(tool, request):
        """
        Simulate a failed Ollama request.

        Raising RuntimeError represents a local model
        that is unavailable or unable to respond.
        """

        raise RuntimeError("Ollama is unavailable")

    # Temporarily replace the real Ollama call only for this test.
    monkeypatch.setattr(main, "run_ollama_agent", fake_ollama_agent)

    response = client.post(
        "/chat",
        json={
            "prompt": "Explain a Python function.",
            "code": "",
            "language": "Python",
        },
    )

    assert response.status_code == 200

    data = response.json()

    # The backend should clearly identify that fallback mode was used.
    assert data["mode"] == "demo"

    # The response should explain that the local model was unavailable.
    assert "configured AI provider is unavailable" in data["response"]

def test_chat_returns_ai_mode_when_ollama_succeeds(monkeypatch):
    """
    Verify that a successful Ollama response is labeled AI mode.
    """

    async def fake_ollama_agent(tool, request):
        """
        Simulate a successful local LLM response.
        """

        return "This is a simulated AI response."

    # Replace the real model call only during this test.
    monkeypatch.setattr(main, "run_ollama_agent", fake_ollama_agent)

    response = client.post(
        "/chat",
        json={
            "prompt": "Explain a Python function.",
            "code": "",
            "language": "Python",
        },
    )

    assert response.status_code == 200

    data = response.json()

    # Successful provider calls must be identified as AI mode.
    assert data["mode"] == "ai"
    assert data["response"] == "This is a simulated AI response."