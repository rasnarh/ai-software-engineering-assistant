import os
from typing import Literal

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from ai_service import run_ai_agent
from ollama_service import run_ollama_agent


app = FastAPI(
    title="AI Software Engineering Assistant API",
    description="Backend API for the AI Software Engineering Assistant capstone project.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://ai-software-engineering-assistant.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AgentRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=12000)
    code: str = Field(default="", max_length=30000)
    language: str = Field(default="Python", max_length=40)


class AgentResponse(BaseModel):
    tool: str
    response: str
    mode: Literal["demo", "ai"] = "demo"


def _code_context(request: AgentRequest) -> str:
    if not request.code.strip():
        return "No code was supplied. Add a code sample for a more targeted result."

    lines = len(request.code.splitlines())

    return (
        f"The submitted {request.language} sample contains "
        f"approximately {lines} line(s)."
    )


def run_demo_agent(tool: str, request: AgentRequest) -> str:
    context = _code_context(request)

    if tool == "chat":
        return (
            "Here is a software-engineering response to your question:\n\n"
            f"{request.prompt.strip()}\n\n"
            "Suggested approach:\n"
            "1. Clarify the expected behavior and inputs.\n"
            "2. Separate the logic into small, testable functions.\n"
            "3. Add a happy-path test and an edge-case test.\n"
            "4. Review error handling before deploying."
        )

    if tool == "explain-code":
        return (
            f"Code explanation ({request.language})\n\n"
            f"{context}\n"
            "The assistant would break the sample into its inputs, main "
            "operations, outputs, dependencies, and possible side effects.\n\n"
            "What to review next:\n"
            "- Confirm the function names describe their responsibilities.\n"
            "- Validate inputs before processing them.\n"
            "- Add a short example showing expected output."
        )

    if tool == "generate-documentation":
        return (
            f"Documentation draft ({request.language})\n\n"
            f"Purpose: {request.prompt.strip()}\n"
            f"{context}\n\n"
            "Inputs: Describe each parameter, its type, and valid values.\n"
            "Process: Explain the main steps in the order they occur.\n"
            "Output: Describe the return value and possible errors.\n"
            "Example: Add a minimal usage example and expected result."
        )

    return (
        f"Debugging review ({request.language})\n\n"
        f"{context}\n"
        "Likely investigation steps:\n"
        "1. Reproduce the issue with the smallest input that fails.\n"
        "2. Check assumptions at the input boundary and log intermediate values.\n"
        "3. Verify types, empty values, loops, and exception paths.\n"
        "4. Add a regression test before applying the fix.\n\n"
        f"Reported issue: {request.prompt.strip()}"
    )


async def run_agent(tool: str, request: AgentRequest) -> AgentResponse:
    """
    Use Ollama locally or Gemini online.

    If the configured AI provider fails, return a Demo response
    and print the actual error in the Render logs for debugging.
    """

    provider = os.getenv("AI_PROVIDER", "ollama").strip().lower()

    try:
        if provider == "ollama":
            ai_response = await run_ollama_agent(tool, request)
        elif provider == "gemini":
            ai_response = await run_ai_agent(tool, request)
        else:
            raise RuntimeError(
                f"Unsupported AI_PROVIDER value: {provider}"
            )

        return AgentResponse(
            tool=tool,
            response=ai_response,
            mode="ai",
        )

    except (httpx.HTTPError, RuntimeError) as error:
        print(f"AI provider error: {error}", flush=True)

        return AgentResponse(
            tool=tool,
            response=(
                "The configured AI provider is unavailable. "
                "This demonstration response was generated instead:\n\n"
                f"{run_demo_agent(tool, request)}"
            ),
            mode="demo",
        )


@app.get("/")
def read_root():
    return {
        "message": "AI Software Engineering Assistant API is running."
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "AI Software Engineering Assistant",
        "version": "0.1.0",
    }


@app.get("/about")
def about():
    return {
        "project": "AI Software Engineering Assistant",
        "developer": "Rasna Husain",
        "course": "CST 499 – Computer Science Capstone",
        "backend": "FastAPI",
        "frontend": "React",
        "ai": "Ollama locally; Gemini for online deployment",
    }


@app.post("/chat", response_model=AgentResponse)
async def chat(request: AgentRequest):
    return await run_agent("chat", request)


@app.post("/explain-code", response_model=AgentResponse)
async def explain_code(request: AgentRequest):
    return await run_agent("explain-code", request)


@app.post("/generate-documentation", response_model=AgentResponse)
async def generate_documentation(request: AgentRequest):
    return await run_agent("generate-documentation", request)


@app.post("/debug", response_model=AgentResponse)
async def debug(request: AgentRequest):
    return await run_agent("debug", request)