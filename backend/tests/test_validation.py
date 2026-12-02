"""
Tests for backend request validation.

These tests verify that invalid user input is rejected
before the request reaches the AI model.
"""

from fastapi.testclient import TestClient

from main import app


# Use FastAPI's test client to call the API without a browser.
client = TestClient(app)


def test_chat_rejects_empty_prompt():
    """
    Verify that an empty prompt is rejected.

    The AgentRequest model requires the prompt to contain
    at least one character, so FastAPI should return HTTP 422.
    """

    response = client.post(
        "/chat",
        json={
            "prompt": "",
            "code": "",
            "language": "Python",
        },
    )

    # HTTP 422 means the request failed validation.
    assert response.status_code == 422