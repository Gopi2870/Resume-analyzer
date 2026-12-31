import re
from app.ai.nlp.extractors.skills import extract_skills

YEARS_REQ_RE = re.compile(r"(\d+)\+?\s+years?", re.IGNORECASE)


def parse_job_description(raw_text: str) -> dict:
    """Extract required skills and experience years from a job description."""
    skills = [s["name"] for s in extract_skills(raw_text)]
    years_match = YEARS_REQ_RE.search(raw_text)
    min_years = int(years_match.group(1)) if years_match else 0
    return {
        "required_skills": skills,
        "min_experience_years": min_years,
    }
