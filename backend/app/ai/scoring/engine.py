from app.ai.nlp.pipeline import analyze_resume_text
from app.ai.scoring.coverage import (
    score_education_relevance,
    score_experience_relevance,
    score_skills_coverage,
)
from app.ai.scoring.keywords import score_keyword_relevance
from app.ai.scoring.structure import score_formatting_quality, score_section_completeness

DEFAULT_WEIGHTS = {
    "keyword_relevance": 0.25,
    "skills_coverage": 0.25,
    "experience_relevance": 0.20,
    "education_relevance": 0.10,
    "section_completeness": 0.10,
    "formatting_quality": 0.10,
}


def compute_ats_score(raw_text: str, job_description: str | None = None) -> dict:
    """Compute an explainable, deterministic estimated ATS compatibility score."""
    nlp = analyze_resume_text(raw_text)
    kw = score_keyword_relevance(raw_text, job_description)
    dims = {
        "keyword_relevance": kw["score"],
        "skills_coverage": score_skills_coverage(nlp["skills"]),
        "experience_relevance": score_experience_relevance(nlp["experience"]),
        "education_relevance": score_education_relevance(nlp["education"]),
        "section_completeness": score_section_completeness(nlp["sections"]),
        "formatting_quality": score_formatting_quality(nlp["word_count"], nlp["contact"]),
    }
    overall = round(sum(dims[k] * DEFAULT_WEIGHTS[k] for k in DEFAULT_WEIGHTS), 2)
    return {
        "overall_score": overall,
        "dimensions": dims,
        "matched_keywords": kw["matched"],
        "missing_keywords": kw["missing"],
    }
