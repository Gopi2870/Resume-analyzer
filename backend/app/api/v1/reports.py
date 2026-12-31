from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from app.ai.scoring.engine import compute_ats_score
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.resume_repository import ResumeRepository

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/{resume_id}/export")
def export_resume_report(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None or not resume.versions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    score = compute_ats_score(resume.versions[-1].raw_text)
    report_text = (
        f"AI Resume Analyzer Report\n"
        f"Title: {resume.title}\n"
        f"Estimated ATS Compatibility: {score['overall_score']}%\n"
        f"Dimensions: {score['dimensions']}\n"
    )
    return Response(
        content=report_text,
        media_type="text/plain",
        headers={"Content-Disposition": f'attachment; filename="{resume.id}_report.txt"'},
    )
