# AI Software Engineering Assistant

An AI-powered web application that assists developers with code explanation,
documentation generation, debugging assistance, and software-engineering
guidance. The current MVP runs in demo mode so it can be demonstrated without
an API key; the agent layer is isolated in the backend for a future Claude API
integration.

## Features

- AI software-engineering chat guidance
- Code explanation workflow
- Documentation draft generation
- Debugging review workflow
- Language selection and optional code input
- FastAPI request validation and CORS configuration
- React/Vite frontend

## Run locally

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local Vite URL shown in the terminal. The frontend expects the API at
`http://localhost:8000`.

## API endpoints

- `GET /health` - service health check
- `POST /chat` - general software-engineering guidance
- `POST /explain-code` - code explanation workflow
- `POST /generate-documentation` - documentation draft workflow
- `POST /debug` - debugging review workflow

Each tool accepts JSON with `prompt`, optional `code`, and optional `language`.

## Scope note

The MVP uses a deterministic demo agent so the application remains safe and
reproducible for evaluation. A production release should add authenticated
provider calls, secret management, automated tests, rate limiting, and
deployment configuration.
