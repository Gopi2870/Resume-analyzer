from pydantic import BaseModel, Field


class ATSScoreRequest(BaseModel):
    job_description: str | None = Field(default=None, description="Optional target job description")


class ATSDimensionScores(BaseModel):
    keyword_relevance: float
    skills_coverage: float
    experience_relevance: float
    education_relevance: float
    section_completeness: float
    formatting_quality: float


class ATSScoreResponse(BaseModel):
    overall_score: float
    disclaimer: str = (
        "Estimated compatibility score based on configurable heuristics; "
        "not an official score from any third-party ATS vendor."
    )
    dimensions: ATSDimensionScores
    matched_keywords: list[str]
    missing_keywords: list[str]
    strengths: list[str]
    weaknesses: list[str]
    recommendations: list[str]
