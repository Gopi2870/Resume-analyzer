from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.ai.generation.bullets import improve_bullet_point
from app.ai.generation.cover_letter import generate_cover_letter
from app.ai.generation.interview import generate_interview_questions
from app.ai.generation.roadmap import generate_career_roadmap
from app.ai.generation.summary import generate_professional_summary
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ai", tags=["ai-assistant"])


class SummaryRequest(BaseModel):
    target_role: str
    skills: list[str]
    experience_years: int = 0


class BulletRequest(BaseModel):
    bullet: str


class CoverLetterRequest(BaseModel):
    target_role: str
    company: str
    matched_skills: list[str]


class InterviewRequest(BaseModel):
    target_role: str
    skills: list[str]


class RoadmapRequest(BaseModel):
    target_role: str
    missing_skills: list[str]


@router.post("/summary")
def create_summary(payload: SummaryRequest, _: User = Depends(get_current_user)) -> dict[str, str]:
    return {"summary": generate_professional_summary(payload.target_role, payload.skills, payload.experience_years)}


@router.post("/bullets")
def rewrite_bullet(payload: BulletRequest, _: User = Depends(get_current_user)) -> dict[str, str]:
    return {"improved_bullet": improve_bullet_point(payload.bullet)}


@router.post("/cover-letter")
def create_cover_letter(payload: CoverLetterRequest, user: User = Depends(get_current_user)) -> dict[str, str]:
    return {
        "cover_letter": generate_cover_letter(
            user.full_name, payload.target_role, payload.company, payload.matched_skills
        )
    }


@router.post("/interview-questions")
def create_interview_questions(payload: InterviewRequest, _: User = Depends(get_current_user)) -> dict:
    return {"questions": generate_interview_questions(payload.target_role, payload.skills)}


@router.post("/roadmap")
def create_roadmap(payload: RoadmapRequest, _: User = Depends(get_current_user)) -> dict:
    return {"roadmap": generate_career_roadmap(payload.target_role, payload.missing_skills)}
