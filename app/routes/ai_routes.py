from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.services.ai_service import ask_gemini
from app.database.connection import get_db

router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"]
)


class AIRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_ai(
    request: AIRequest,
    db: Session = Depends(get_db)
):
    try:
        answer = ask_gemini(request.question, db)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )