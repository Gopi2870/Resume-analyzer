from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.engagement import SavedRecommendation
from app.models.user import User

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


class SaveRecommendationRequest(BaseModel):
    resume_id: str
    category: str = Field(..., min_length=2, max_length=80)
    content: str = Field(..., min_length=5)


@router.post("")
def save_recommendation(
    payload: SaveRecommendationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    rec = SavedRecommendation(
        user_id=current_user.id,
        resume_id=payload.resume_id,
        category=payload.category,
        content=payload.content,
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return {"id": rec.id, "category": rec.category, "content": rec.content}


@router.get("")
def list_saved_recommendations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    stmt = (
        select(SavedRecommendation)
        .where(SavedRecommendation.user_id == current_user.id)
        .order_by(SavedRecommendation.created_at.desc())
        .limit(50)
    )
    return [
        {"id": r.id, "resume_id": r.resume_id, "category": r.category, "content": r.content}
        for r in db.scalars(stmt)
    ]
