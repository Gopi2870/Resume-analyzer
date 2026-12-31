import re

SECTION_ALIASES: dict[str, tuple[str, ...]] = {
    "summary": ("summary", "professional summary", "profile", "objective", "about me"),
    "skills": ("skills", "technical skills", "core competencies", "technologies", "tech stack"),
    "experience": ("experience", "work experience", "employment", "professional experience", "work history"),
    "education": ("education", "academic background", "qualifications"),
    "projects": ("projects", "key projects", "personal projects"),
    "certifications": ("certifications", "licenses", "certificates", "awards"),
}


def detect_sections(normalized_text: str) -> dict[str, str]:
    """Split normalized resume text into canonical sections."""
    sections: dict[str, list[str]] = {"header": []}
    current = "header"

    for line in normalized_text.split("\n"):
        cleaned = re.sub(r"[:\-–—]+$", "", line.strip()).lower()
        matched = None
        if len(cleaned) <= 45:
            for canonical, aliases in SECTION_ALIASES.items():
                if cleaned in aliases:
                    matched = canonical
                    break
        if matched:
            current = matched
            sections.setdefault(current, [])
        else:
            sections.setdefault(current, []).append(line)

    return {k: "\n".join(v).strip() for k, v in sections.items() if "\n".join(v).strip()}
