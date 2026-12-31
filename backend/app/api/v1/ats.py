from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.ai.recommendations.ats_advisor import generate_ats_feedback
from app.ai.scoring.engine import compute_ats_score
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.resume_repository import ResumeRepository
from app.schemas.ats import ATSDimensionScores, ATSScoreRequest, ATSScoreResponse

router = APIRouter(prefix="/ats", tags=["ats"])


@router.post("/score/{resume_id}", response_model=ATSScoreResponse)
def score_resume(
    resume_id: str,
    payload: ATSScoreRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ATSScoreResponse:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None or not resume.versions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    raw_text = resume.versions[-1].raw_text
    result = compute_ats_score(raw_text, payload.job_description)
    feedback = generate_ats_feedback(result["dimensions"], result["missing_keywords"])
    return ATSScoreResponse(
        overall_score=result["overall_score"],
        dimensions=ATSDimensionScores(**result["dimensions"]),
        matched_keywords=result["matched_keywords"],
        missing_keywords=result["missing_keywords"],
        strengths=feedback["strengths"],
        weaknesses=feedback["weaknesses"],
        recommendations=feedback["recommendations"],
    )
