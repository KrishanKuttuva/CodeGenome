from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.github import router as github_router
from app.api.questions import router as questions_router

app = FastAPI(
    title="CodeGenome",
    description="AI-powered codebase understanding and analysis",
    version="0.1.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(github_router)
app.include_router(questions_router, prefix="/api")


@app.get("/")
def root():
    return FileResponse("static/index.html")


@app.get("/health")
def health_check():
    return {"status": "healthy"}