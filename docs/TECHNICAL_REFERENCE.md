# AI Software Engineering Assistant
## Technical Reference and Learning Guide

Developer: Rasna Husain  
Course: CST 499 – Computer Science Capstone

---

## Purpose of This Document

This document explains the technical concepts, tools, programming terms, and technologies used in the project.

It is separate from the Project Development Log.

- The Development Log records what we did and why.
- This Technical Reference explains what the concepts mean.
- Examples are included to support future learning and review.

---

## 1. Full-Stack Application

A full-stack application includes both the frontend and backend.

### Frontend

The frontend is the part the user sees and interacts with.

This project uses:

```text
React
JavaScript
JSX
CSS
Vite

---

## 21. Created the Technical Reference

A separate file named `TECHNICAL_REFERENCE.md` was created inside the `docs` folder.

This document was created so the project has two different documentation purposes:

- `PROJECT_DEVELOPMENT_LOG.md` records the development process, questions, mistakes, decisions, commands, and test results.
- `TECHNICAL_REFERENCE.md` explains technical concepts, definitions, examples, technologies, and learning resources.

The Technical Reference includes explanations of:

- React
- JSX
- React state
- FastAPI
- API endpoints
- HTTP methods
- JSON
- Pydantic validation
- HTTP status codes
- CORS
- Async and await
- httpx
- Ollama
- Large language models
- AI mode and demo mode
- Error handling
- Markdown
- Virtual environments
- Dependencies
- pytest testing
- linting
- production builds
- authentication
- Git

This separation makes the documentation easier to understand and maintain. The development log explains the project history, while the technical reference acts as a learning guide.

### CI/CD

GitHub Actions provides continuous integration for the project.

The workflow automatically runs when changes are pushed to the `main` branch. It:

1. Installs backend dependencies.
2. Runs the FastAPI backend tests.
3. Installs frontend dependencies.
4. Runs the frontend lint check.
5. Builds the React/Vite frontend.

The workflow is stored at:

`.github/workflows/ci.yml`

The project’s latest workflow completed successfully.