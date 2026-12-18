from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import traceback

from app.services.repository_analyzer import RepositoryAnalyzer

router = APIRouter()
analyzer = RepositoryAnalyzer()


class QuestionRequest(BaseModel):
    repository_url: str
    question: str


@router.post("/ask")
async def ask_codebase(request: QuestionRequest):

    try:
        await analyzer.analyze_repository(request.repository_url)

        answer = analyzer.ask_question(
            request.question,
            analyzer.source_files
        )

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as error:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )