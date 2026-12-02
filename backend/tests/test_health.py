"""
Basic health-check test for the FastAPI backend.

This test does not call Ollama. It only verifies that the API starts
and that the health endpoint returns the expected response.
"""

from fastapi.testclient import TestClient

from main import app


# TestClient allows us to call FastAPI routes without opening a browser.
client = TestClient(app)


def test_health_endpoint():
    """
    Verify that the backend reports a healthy application status.

    We check both:
    1. The HTTP status code is successful.
    2. The JSON response contains the expected health information.
    """

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "AI Software Engineering Assistant"