def generate_ats_feedback(dimensions: dict[str, float], missing_keywords: list[str]) -> dict[str, list[str]]:
    """Generate explainable strengths, weaknesses, and actionable recommendations."""
    strengths: list[str] = []
    weaknesses: list[str] = []
    recommendations: list[str] = []

    if dimensions.get("skills_coverage", 0) >= 70:
        strengths.append("Strong breadth of recognized technical skills.")
    else:
        weaknesses.append("Limited technical skills coverage detected.")
        recommendations.append("Add a dedicated Technical Skills section with relevant tools and frameworks.")

    if dimensions.get("section_completeness", 0) >= 75:
        strengths.append("Core resume sections (Summary, Skills, Experience, Education) are well-structured.")
    else:
        weaknesses.append("One or more core resume sections are missing or unlabeled.")
        recommendations.append("Use clear section headings: Summary, Skills, Experience, Education.")

    if dimensions.get("formatting_quality", 0) < 70:
        weaknesses.append("Formatting or contact details could be improved.")
        recommendations.append("Ensure email, phone/LinkedIn, and balanced length (200–1100 words) are present.")

    if missing_keywords:
        top_missing = ", ".join(missing_keywords[:8])
        recommendations.append(f"Consider truthfully incorporating relevant missing keywords: {top_missing}.")

    return {
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations,
    }
