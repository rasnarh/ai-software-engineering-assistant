"""
Tests for Ollama prompt construction.

These tests do not call the live Ollama model.
They verify that the application builds the correct
instructions and user message before making an AI request.
"""

from types import SimpleNamespace

from ollama_service import build_system_instruction, build_user_message


def test_system_instruction_matches_selected_tool():
    """
    Verify that the selected tool receives specialized instructions.
    """

    instruction = build_system_instruction("debug")

    assert "debugging assistant" in instruction.lower()
    assert "hypotheses" in instruction.lower()


def test_user_message_contains_request_context():
    """
    Verify that the user message includes the question,
    programming language, and code sample.
    """

    request = SimpleNamespace(
        prompt="Explain this function.",
        code="def greet():\n    return 'Hello'",
        language="Python",
    )

    message = build_user_message("explain-code", request)

    assert "explain-code" in message
    assert "Explain this function." in message
    assert "Python" in message
    assert "def greet()" in message
    assert "return 'Hello'" in message