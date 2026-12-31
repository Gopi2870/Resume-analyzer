from typing import Any
from app.ai.nlp.extractors.certifications import extract_certifications
from app.ai.nlp.extractors.contact import extract_contact_info
from app.ai.nlp.extractors.education import extract_education
from app.ai.nlp.extractors.experience import extract_experience
from app.ai.nlp.extractors.projects import extract_projects
from app.ai.nlp.extractors.skills import extract_skills
from app.ai.nlp.normalizer import normalize_resume_text
from app.ai.nlp.section_detector import detect_sections


def analyze_resume_text(raw_text: str) -> dict[str, Any]:
    """Run the end-to-end NLP extraction pipeline on raw resume text."""
    normalized = normalize_resume_text(raw_text)
    sections = detect_sections(normalized)
    return {
        "normalized_text": normalized,
        "sections": sections,
        "contact": extract_contact_info(normalized),
        "skills": extract_skills(normalized),
        "experience": extract_experience(sections.get("experience", "")),
        "education": extract_education(sections.get("education", "")),
        "projects": extract_projects(sections.get("projects", "")),
        "certifications": extract_certifications(sections.get("certifications", "")),
        "word_count": len(normalized.split()),
    }
