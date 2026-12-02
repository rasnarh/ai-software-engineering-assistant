"""
Tests for the FastAPI about endpoint.

This test verifies that the API returns accurate project
and technology information.
"""

from fastapi.testclient import TestClient

from main import app


# Create a test client without opening a browser or starting another server.
client = TestClient(app)


def test_about_endpoint():
    """
    Verify that the about endpoint returns the expected project details.
    """

    response = client.get("/about")

    # The endpoint should respond successfully.
    assert response.status_code == 200

    data = response.json()

    # Confirm the response identifies the correct capstone project.
    assert data["project"] == "AI Software Engineering Assistant"
    assert data["developer"] == "Rasna Husain"
    assert data["course"] == "CST 499 – Computer Science Capstone"

    # Confirm the main technologies are listed.
    assert data["backend"] == "FastAPI"
    assert data["frontend"] == "React"
    assert data["ai"] == "Ollama locally; Gemini for online deployment"