from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.ai.nlp.pipeline import analyze_resume_text
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.resume_repository import ResumeRepository

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/{resume_id}")
def run_resume_analysis(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None or not resume.versions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    latest = resume.versions[-1]
    result = analyze_resume_text(latest.raw_text)
    return {
        "resume_id": resume.id,
        "version_number": latest.version_number,
        "analysis": result,
    }
