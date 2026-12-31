from collections import Counter
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.ai.nlp.extractors.skills import extract_skills
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.resume import Resume
from app.models.user import User

router = APIRouter(prefix="/analytics/skills", tags=["analytics"])


@router.get("/distribution")
def get_skill_distribution(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict[str, int | str]]:
    """Aggregate skill category distribution across all resumes owned by the user."""
    resumes = list(db.scalars(select(Resume).where(Resume.user_id == current_user.id)))
    counts: Counter[str] = Counter()
    for resume in resumes:
        if resume.versions:
            for skill in extract_skills(resume.versions[-1].raw_text):
                counts[skill["category"]] += 1
    return [{"category": cat, "count": cnt} for cat, cnt in counts.most_common()]
