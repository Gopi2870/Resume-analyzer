from app.ai.generation.provider import get_ai_provider


def generate_cover_letter(
    candidate_name: str,
    target_role: str,
    company: str,
    matched_skills: list[str],
) -> str:
    """Generate a tailored cover letter grounded in verified candidate skills."""
    skills_str = ", ".join(matched_skills[:6]) if matched_skills else "software development"
    fallback = (
        f"Dear Hiring Team at {company},\n\n"
        f"I am excited to apply for the {target_role} position. My background in {skills_str} "
        f"aligns closely with your team's technical needs.\n\n"
        f"I look forward to discussing how I can contribute to {company}.\n\n"
        f"Sincerely,\n{candidate_name}"
    )
    prompt = f"Draft a cover letter for {candidate_name} applying to {target_role} at {company}."
    return get_ai_provider().generate(prompt, fallback)
