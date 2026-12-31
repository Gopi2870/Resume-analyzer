def generate_career_roadmap(target_role: str, missing_skills: list[str]) -> list[dict[str, str]]:
    """Generate a phased learning roadmap for missing target-role skills."""
    if not missing_skills:
        return [
            {
                "phase": "Phase 1 (Weeks 1-2)",
                "focus": f"Deepen architecture & system design for {target_role}",
                "deliverable": "Build and document a production-grade portfolio project.",
            }
        ]
    roadmap = []
    for idx, skill in enumerate(missing_skills[:5], start=1):
        roadmap.append(
            {
                "phase": f"Step {idx}",
                "focus": f"Learn {skill} fundamentals and best practices",
                "deliverable": f"Complete a hands-on mini-project using {skill}.",
            }
        )
    return roadmap
