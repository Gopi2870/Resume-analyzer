import re

SKILL_TAXONOMY: dict[str, list[str]] = {
    "languages": ["Python", "Java", "TypeScript", "JavaScript", "Go", "Rust", "C++", "SQL"],
    "backend": ["FastAPI", "Django", "Flask", "Spring Boot", "Node.js", "Express", "GraphQL", "REST API"],
    "frontend": ["React", "Next.js", "Vue", "Angular", "Tailwind CSS", "HTML", "CSS", "Vite"],
    "data_ai": [
        "PyTorch", "TensorFlow", "Scikit-learn", "spaCy", "NLTK", "Pandas",
        "NumPy", "Hugging Face", "Sentence Transformers", "NLP", "Machine Learning",
    ],
    "databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite", "Elasticsearch"],
    "devops": ["Docker", "Kubernetes", "AWS", "GCP", "Azure", "GitHub Actions", "Terraform", "Linux"],
    "testing": ["Pytest", "Vitest", "Playwright", "JUnit", "Selenium"],
}


def extract_skills(text: str) -> list[dict[str, str]]:
    """Extract recognized technical skills with their category."""
    found: list[dict[str, str]] = []
    seen: set[str] = set()
    for category, skills in SKILL_TAXONOMY.items():
        for skill in skills:
            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
            if re.search(pattern, text, re.IGNORECASE):
                key = skill.lower()
                if key not in seen:
                    seen.add(key)
                    found.append({"name": skill, "category": category})
    return found
