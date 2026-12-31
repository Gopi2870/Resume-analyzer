from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from app.ai.nlp.version_diff import diff_resume_versions
from app.ai.scoring.comparator import compare_ats_before_after
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/versions", tags=["resume-versions"])


class VersionCompareRequest(BaseModel):
    old_text: str = Field(..., min_length=10)
    new_text: str = Field(..., min_length=10)
    job_description: str | None = None


@router.post("/compare")
def compare_versions(
    payload: VersionCompareRequest,
    _: User = Depends(get_current_user),
) -> dict:
    """Compare two resume versions for text diff, duplicate check, and ATS score delta."""
    diff = diff_resume_versions(payload.old_text, payload.new_text)
    ats_delta = compare_ats_before_after(payload.old_text, payload.new_text, payload.job_description)
    return {
        "diff": diff,
        "ats_comparison": ats_delta,
    }
