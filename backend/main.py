from fastapi import FastAPI

app = FastAPI(
    title="AI Software Engineering Assistant API",
    description="Backend API for the AI Software Engineering Assistant capstone project.",
    version="0.1.0",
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
        "version": "0.1.0"
    }


@app.get("/about")
def about():
    return {
        "project": "AI Software Engineering Assistant",
        "developer": "Rasna Husain",
        "course": "CST 499 – Computer Science Capstone",
        "backend": "FastAPI",
        "frontend": "React (Coming Soon)",
        "ai": "Claude API (Coming Soon)"
    }


@app.post("/chat")
def chat():
    return {
        "message": "Chat endpoint coming soon."
    }


@app.post("/explain-code")
def explain_code():
    return {
        "message": "Code explanation endpoint coming soon."
    }


@app.post("/generate-documentation")
def generate_documentation():
    return {
        "message": "Documentation generation endpoint coming soon."
    }


@app.post("/debug")
def debug():
    return {
        "message": "Debug assistant endpoint coming soon."
    }