from app.ai.generation.provider import get_ai_provider


def generate_professional_summary(
    target_role: str,
    skills: list[str],
    experience_years: int = 0,
) -> str:
    """Generate a truthful professional summary grounded only in provided skills and experience."""
    top_skills = ", ".join(skills[:6]) if skills else "software engineering"
    years_phrase = f"{experience_years}+ years of experience" if experience_years > 0 else "hands-on experience"
    fallback = (
        f"Results-oriented {target_role} with {years_phrase} in {top_skills}. "
        f"Focused on delivering reliable, maintainable solutions aligned with team goals."
    )
    prompt = f"Write a concise summary for {target_role} using only skills: {top_skills}."
    return get_ai_provider().generate(prompt, fallback)
