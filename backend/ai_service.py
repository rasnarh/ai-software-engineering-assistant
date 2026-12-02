import os
from typing import Any

import httpx

from ollama_service import build_system_instruction, build_user_message


GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    "models/gemini-2.5-flash:generateContent"
)


async def run_ai_agent(tool: str, request: Any) -> str:
    """
    Choose the AI provider using the AI_PROVIDER environment variable.

    Local development defaults to Ollama.
    Online deployment uses Gemini when configured.
    """

    provider = os.getenv("AI_PROVIDER", "ollama").lower()

    if provider == "gemini":
        return await run_gemini_agent(tool, request)

    from ollama_service import run_ollama_agent

    return await run_ollama_agent(tool, request)


async def run_gemini_agent(tool: str, request: Any) -> str:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")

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

    async with httpx.AsyncClient(timeout=90.0) as client:
        response = await client.post(
            GEMINI_URL,
            headers=headers,
            json=payload,
        )
        response.raise_for_status()

    data = response.json()

    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError) as error:
        raise RuntimeError(
            "Gemini returned an unexpected response format."
        ) from error