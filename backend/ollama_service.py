"""
Ollama integration for the AI Software Engineering Assistant.

This module keeps local LLM communication separate from FastAPI routes.
That separation makes the application easier to test and allows us to replace
Ollama with Claude or another provider later without rewriting the frontend.
"""

import httpx


# Ollama runs locally on the developer's computer.
# The default model is the coding model we downloaded.
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
OLLAMA_MODEL = "qwen2.5-coder:7b"


def build_system_instruction(tool: str) -> str:
    """
    Create the system instruction for the selected assistant tool.

    The tool-specific instruction helps the same LLM behave differently for
    chat, code explanation, documentation, and debugging tasks.
    """

    instructions = {
        "chat": (
            "You are a helpful software engineering assistant. "
            "Answer technical questions clearly and explain your reasoning."
        ),
        "explain-code": (
            "You explain source code for developers. "
            "Describe the purpose, inputs, logic, outputs, dependencies, "
            "side effects, and possible improvements."
        ),
        "generate-documentation": (
            "You generate clear technical documentation. "
            "Include purpose, parameters, return values, errors, usage examples, "
            "and important implementation notes."
        ),
        "debug": (
            "You are a debugging assistant. "
            "Separate observed facts from hypotheses. "
            "Explain likely causes, investigation steps, and possible fixes. "
            "Never claim that a suggestion is guaranteed to solve the problem."
        ),
    }

    return instructions.get(
        tool,
        "You are a careful software engineering assistant.",
    )


def build_user_message(tool: str, request) -> str:
    """
    Combine the user's prompt, language, and optional code into one message.

    The backend owns this prompt construction so the frontend remains focused
    on collecting user input and displaying the result.
    """

    code_section = request.code.strip()

    if code_section:
        code_context = (
            f"\n\nProgramming language: {request.language}\n"
            f"Code sample:\n```{request.language.lower()}\n"
            f"{code_section}\n```"
        )
    else:
        code_context = (
            f"\n\nProgramming language: {request.language}\n"
            "No code sample was provided."
        )

    return (
        f"Requested tool: {tool}\n"
        f"User request:\n{request.prompt.strip()}"
        f"{code_context}"
    )


async def run_ollama_agent(tool: str, request) -> str:
    """
    Send a request to the local Ollama model and return its text response.

    `stream` is disabled for the first implementation because the frontend
    currently expects one complete response. Streaming can be added later
    after the basic request-and-response workflow is verified.
    """

    payload = {
        "model": OLLAMA_MODEL,
        "stream": False,
        "messages": [
            {
                "role": "system",
                "content": build_system_instruction(tool),
            },
            {
                "role": "user",
                "content": build_user_message(tool, request),
            },
        ],
    }

    # The timeout prevents the backend from waiting forever if the local model
    # is unavailable or the computer needs more time to generate a response.
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(OLLAMA_URL, json=payload)
        response.raise_for_status()

    response_data = response.json()
    message = response_data.get("message", {})
    generated_text = message.get("content", "").strip()

    if not generated_text:
        raise RuntimeError("Ollama returned an empty response.")

    return generated_text