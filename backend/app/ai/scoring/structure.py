CORE_SECTIONS = ("summary", "skills", "experience", "education")


def score_section_completeness(sections: dict[str, str]) -> float:
    """Score presence of core resume sections."""
    present = sum(1 for sec in CORE_SECTIONS if sec in sections and sections[sec].strip())
    return round((present / len(CORE_SECTIONS)) * 100.0, 2)


def score_formatting_quality(word_count: int, contact: dict[str, str | None]) -> float:
    """Score length balance and contact-info completeness."""
    score = 40.0
    if 200 <= word_count <= 1100:
        score += 35.0
    elif word_count >= 80:
        score += 15.0
    if contact.get("email"):
        score += 15.0
    if contact.get("phone") or contact.get("linkedin"):
        score += 10.0
    return round(min(100.0, score), 2)
