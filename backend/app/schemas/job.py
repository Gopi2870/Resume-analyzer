from pydantic import BaseModel, Field


class JobDescriptionCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    company: str | None = Field(default=None, max_length=150)
    raw_text: str = Field(..., min_length=20)


class JobMatchRequest(BaseModel):
    job_description: str = Field(..., min_length=20)
    title: str = "Target Role"


class JobMatchResponse(BaseModel):
    title: str
    similarity_score: float
    skill_coverage: float
    matched_skills: list[str]
    missing_skills: list[str]
    disclaimer: str = (
        "Suitability metrics are advisory estimates only and do not guarantee job qualification."
    )
