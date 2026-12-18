
from fastapi import FastAPI

from app.api.github import router as github_router

app = FastAPI(
    title="CodeGenome",
    description="AI-powered codebase understanding and analysis",
    version="0.1.0"
)

app.include_router(github_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to CodeGenome",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

