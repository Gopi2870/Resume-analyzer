from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from app.ai.matching.multi_job import compare_resume_against_jobs
from app.ai.scoring.engine import compute_ats_score
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/bulk", tags=["bulk-processing"])


class BulkCandidateItem(BaseModel):
    candidate_name: str = Field(..., min_length=1, max_length=120)
    resume_text: str = Field(..., min_length=20)


class BulkEvaluateRequest(BaseModel):
    job_description: str = Field(..., min_length=20)
    candidates: list[BulkCandidateItem] = Field(..., min_length=1, max_length=50)


@router.post("/evaluate")
def evaluate_candidates_bulk(
    payload: BulkEvaluateRequest,
    _: User = Depends(get_current_user),
) -> dict:
    """Evaluate and rank multiple candidate resumes against a job description."""
    ranked = []
    for item in payload.candidates:
        ats = compute_ats_score(item.resume_text, payload.job_description)
        match = compare_resume_against_jobs(
            item.resume_text,
            [{"title": "Target Role", "description": payload.job_description}],
        )[0]
        ranked.append(
            {
                "candidate_name": item.candidate_name,
                "ats_score": ats["overall_score"],
                "match_score": match["combined_score"],
                "matched_skills": match["matched_skills"],
                "missing_skills": match["missing_skills"],
            }
        )
    ranked.sort(key=lambda c: (c["match_score"], c["ats_score"]), reverse=True)
    return {"total_evaluated": len(ranked), "candidates": ranked}
