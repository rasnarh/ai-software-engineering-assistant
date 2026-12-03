import os
from typing import Any

import httpx

from ollama_service import build_system_instruction, build_user_message


GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    "models/gemini-3.5-flash-lite:generateContent")


async def run_ai_agent(tool: str, request: Any) -> str:
    """
    Select the configured AI provider.

    Local development defaults to Ollama.
    Online deployment uses Gemini when AI_PROVIDER=gemini.
    """

    provider = os.getenv("AI_PROVIDER", "ollama").strip().lower()

    if provider == "gemini":
        return await run_gemini_agent(tool, request)

    if provider == "ollama":
        from ollama_service import run_ollama_agent

        return await run_ollama_agent(tool, request)

    raise RuntimeError(
        f"Unsupported AI_PROVIDER value: {provider}"
    )


async def run_gemini_agent(tool: str, request: Any) -> str:
    """
    Send the assistant request to Gemini and return its response text.
    """

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured."
        )

    system_instruction = build_system_instruction(tool)
    user_message = build_user_message(tool, request)

    payload = {
        "systemInstruction": {
            "parts": [
                {
                    "text": system_instruction,
                }
            ],
        },
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": user_message,
                    }
                ],
            }
        ],
    }

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(
                GEMINI_URL,
                headers=headers,
                json=payload,
            )

            response.raise_for_status()

    except httpx.HTTPStatusError as error:
        error_details = error.response.text[:1000]

        raise RuntimeError(
            f"Gemini API error "
            f"{error.response.status_code}: {error_details}"
        ) from error

    except httpx.RequestError as error:
        raise RuntimeError(
            f"Gemini network error: {error}"
        ) from error

    data = response.json()

    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]

    except (KeyError, IndexError, TypeError) as error:
        raise RuntimeError(
            "Gemini returned an unexpected response format."
        ) from error