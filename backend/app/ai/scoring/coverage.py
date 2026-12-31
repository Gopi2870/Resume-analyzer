def score_skills_coverage(extracted_skills: list[dict[str, str]]) -> float:
    """Score breadth of extracted technical skills (0-100)."""
    count = len(extracted_skills)
    if count >= 12:
        return 100.0
    if count == 0:
        return 20.0
    return round(min(100.0, 20.0 + (count / 12.0) * 80.0), 2)


def score_experience_relevance(experiences: list[dict[str, str]]) -> float:
    """Score presence and depth of structured experience entries."""
    if not experiences:
        return 35.0
    return round(min(100.0, 55.0 + len(experiences) * 15.0), 2)


def score_education_relevance(education: list[dict[str, str]]) -> float:
    """Score presence of structured education entries."""
    if not education:
        return 45.0
    return round(min(100.0, 75.0 + len(education) * 12.5), 2)
