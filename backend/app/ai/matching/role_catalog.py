from app.ai.matching.skill_gap import analyze_skill_gap

ROLE_SKILL_CATALOG: dict[str, list[str]] = {
    "Python Developer": ["Python", "FastAPI", "Django", "PostgreSQL", "Docker", "Pytest"],
    "Java Developer": ["Java", "Spring Boot", "SQL", "Docker", "JUnit", "REST API"],
    "AI/ML Engineer": ["Python", "PyTorch", "TensorFlow", "Scikit-learn", "NLP", "Docker"],
    "Data Analyst": ["SQL", "Python", "Pandas", "NumPy"],
    "Data Scientist": ["Python", "Pandas", "Scikit-learn", "Machine Learning", "SQL"],
    "Frontend Developer": ["TypeScript", "JavaScript", "React", "Tailwind CSS", "HTML", "CSS"],
    "Backend Developer": ["Python", "FastAPI", "PostgreSQL", "Redis", "Docker", "REST API"],
    "Full Stack Developer": ["TypeScript", "React", "Python", "FastAPI", "PostgreSQL", "Docker"],
    "DevOps Engineer": ["Docker", "Kubernetes", "AWS", "Linux", "GitHub Actions", "Terraform"],
    "Cybersecurity Analyst": ["Linux", "Python", "AWS"],
    "Software Tester": ["Pytest", "Vitest", "Playwright", "Selenium", "Python"],
}


def rank_suitable_roles(resume_skills: list[str]) -> list[dict]:
    """Rank all 11 target job categories by skill coverage."""
    rankings = []
    for role, req_skills in ROLE_SKILL_CATALOG.items():
        gap = analyze_skill_gap(resume_skills, req_skills)
        rankings.append(
            {
                "role": role,
                "coverage": gap["coverage"],
                "matched_skills": gap["matched"],
                "missing_skills": gap["missing"],
            }
        )
    return sorted(rankings, key=lambda r: r["coverage"], reverse=True)
