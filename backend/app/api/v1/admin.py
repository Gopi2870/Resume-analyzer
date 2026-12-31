from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.dependencies.auth import require_role
from app.models.resume import Resume
from app.models.user import User
from app.schemas.user import UserResponse

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/stats")
def get_system_stats(
    _: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
) -> dict[str, int]:
    total_users = db.scalar(select(func.count(User.id))) or 0
    total_resumes = db.scalar(select(func.count(Resume.id))) or 0
    return {
        "total_users": int(total_users),
        "total_resumes": int(total_resumes),
    }


@router.get("/users", response_model=list[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 50,
    _: User = Depends(require_role("admin")),
    db: Session = Depends(get_db),
) -> list[UserResponse]:
    users = list(db.scalars(select(User).offset(skip).limit(limit)))
    return [UserResponse.model_validate(u) for u in users]
