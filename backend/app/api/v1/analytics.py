from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.ats import ATSReport
from app.models.resume import Resume
from app.models.user import User

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/overview")
def get_user_analytics_overview(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    resume_count = db.scalar(
        select(func.count(Resume.id)).where(Resume.user_id == current_user.id)
    ) or 0
    avg_ats = db.scalar(
        select(func.avg(ATSReport.overall_score)).where(ATSReport.user_id == current_user.id)
    )
    return {
        "resume_count": int(resume_count),
        "average_ats_score": round(float(avg_ats), 2) if avg_ats is not None else None,
    }


@router.get("/ats-history")
def get_ats_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    stmt = (
        select(ATSReport)
        .where(ATSReport.user_id == current_user.id)
        .order_by(ATSReport.created_at.asc())
        .limit(30)
    )
    reports = list(db.scalars(stmt))
    return [
        {
            "id": r.id,
            "resume_id": r.resume_id,
            "overall_score": r.overall_score,
            "created_at": r.created_at.isoformat(),
        }
        for r in reports
    ]
