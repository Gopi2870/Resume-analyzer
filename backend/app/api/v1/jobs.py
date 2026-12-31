from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.ai.matching.job_parser import parse_job_description
from app.ai.matching.role_catalog import rank_suitable_roles
from app.ai.matching.similarity import cosine_similarity_score
from app.ai.matching.skill_gap import analyze_skill_gap
from app.ai.nlp.extractors.skills import extract_skills
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.resume_repository import ResumeRepository
from app.schemas.job import JobMatchRequest, JobMatchResponse

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("/match/{resume_id}", response_model=JobMatchResponse)
def match_resume_to_job(
    resume_id: str,
    payload: JobMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> JobMatchResponse:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None or not resume.versions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    raw_text = resume.versions[-1].raw_text
    resume_skills = [s["name"] for s in extract_skills(raw_text)]
    parsed_jd = parse_job_description(payload.job_description)
    gap = analyze_skill_gap(resume_skills, parsed_jd["required_skills"])
    similarity = cosine_similarity_score(raw_text, payload.job_description)
    return JobMatchResponse(
        title=payload.title,
        similarity_score=similarity,
        skill_coverage=gap["coverage"],
        matched_skills=gap["matched"],
        missing_skills=gap["missing"],
    )


@router.get("/recommendations/{resume_id}")
def recommend_roles(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None or not resume.versions:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    resume_skills = [s["name"] for s in extract_skills(resume.versions[-1].raw_text)]
    return {"resume_id": resume.id, "recommendations": rank_suitable_roles(resume_skills)}
