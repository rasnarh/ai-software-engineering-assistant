# AI Software Engineering Assistant
## Project Development Log

Developer: Rasna Husain  
Course: CST 499 – Computer Science Capstone  
Project type: Full-stack AI software engineering assistant  
Date: December 2, 2026

---

## 1. Project Goal

The goal of this project is to build a web application that helps software developers:

- Ask software engineering questions
- Explain source code
- Generate technical documentation
- Identify and debug code problems
- Receive responses from a local large language model

The application uses a React frontend, a FastAPI backend, and Ollama running locally.

---

## 2. Why the Application Uses an LLM

The application is intended to provide intelligent explanations and recommendations. A regular program can follow fixed rules, but an LLM can interpret natural-language questions and different code samples.

The LLM allows the application to:

- Understand user questions
- Analyze code context
- Explain programming concepts
- Generate documentation
- Suggest debugging steps

---

## 3. Technology Decisions

### React

React was used for the frontend because it allows the interface to be divided into reusable components and updated when the user interacts with the page.

### FastAPI

FastAPI was used for the backend because it provides Python API routes, request validation, automatic API documentation, and good support for asynchronous functions.

### Ollama

Ollama was selected because it allows the project to use an LLM locally without paying for API credits.

The local model used was:

```text
qwen2.5-coder:7b

## CI/CD Automation Completed

- Added a GitHub Actions workflow at `.github/workflows/ci.yml`.
- Backend tests run automatically on pushes to `main`.
- Frontend ESLint checks run automatically.
- Frontend production builds run automatically.
- Fixed a duplicate test-file collection issue.
- Verified the successful workflow run on GitHub Actions.
- Final CI result: backend tests, frontend lint, and frontend build all passed.