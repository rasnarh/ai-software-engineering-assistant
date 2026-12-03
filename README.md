# AI Software Engineering Assistant

An AI-powered web application that helps developers explain code, generate documentation, analyze bugs, answer technical questions, and receive software-engineering guidance.

## Live Application

Frontend: https://ai-software-engineering-assistant.vercel.app

Backend API: https://ai-software-engineering-assistant-1.onrender.com

## Features

- AI Chat for software-engineering questions
- Code explanation
- Documentation generation
- Debugging assistance
- Multiple programming-language selection
- Code sample input
- AI response mode indicator
- Demo fallback response when the AI provider is unavailable
- Responsive React interface
- FastAPI backend
- Gemini API integration for online deployment
- Ollama integration for local development
- Automated backend testing
- Frontend linting and production builds
- GitHub Actions CI workflow
- Cloud deployment through Vercel and Render

## Technology Stack

### Frontend

- React
- JavaScript
- Vite
- ESLint
- Vercel

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic
- HTTPX
- Pytest
- Render

### Artificial Intelligence

- Google Gemini API for online deployment
- Ollama for local development
- Prompt-based software-engineering assistance

## How It Works

The user selects an assistant tool, enters a question, optionally provides a code sample, and selects a programming language.

The React frontend sends the request to the FastAPI backend. The backend selects the configured AI provider and sends the request to Gemini or Ollama. The response is returned to the frontend and displayed as either AI mode or demo mode.

## Available Assistant Tools

### AI Chat

Answers general software-engineering questions and provides development guidance.

### Explain Code

Explains the purpose, inputs, logic, outputs, dependencies, and possible edge cases in a code sample.

### Generate Documentation

Creates a documentation draft describing the purpose, inputs, process, output, errors, and usage examples.

### Debug Code

Provides debugging suggestions, investigation steps, possible causes, and regression-testing recommendations.

## Local Development

### Backend

From the project root:

```bash
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
PYTHONPATH=backend uvicorn backend.main:app --reload