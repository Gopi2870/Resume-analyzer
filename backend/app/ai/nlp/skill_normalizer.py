SKILL_ALIASES: dict[str, str] = {
    "py": "Python",
    "python3": "Python",
    "js": "JavaScript",
    "ts": "TypeScript",
    "reactjs": "React",
    "react.js": "React",
    "nextjs": "Next.js",
    "nodejs": "Node.js",
    "node": "Node.js",
    "postgres": "PostgreSQL",
    "psql": "PostgreSQL",
    "k8s": "Kubernetes",
    "tf": "TensorFlow",
    "sklearn": "Scikit-learn",
    "tailwindcss": "Tailwind CSS",
    "gh actions": "GitHub Actions",
    "ci/cd": "CI/CD",
    "ml": "Machine Learning",
    "dl": "Deep Learning",
    "nlp": "NLP",
}


def normalize_skill_name(raw_skill: str) -> str:
    """Normalize a raw skill string to its canonical display name."""
    cleaned = raw_skill.strip()
    return SKILL_ALIASES.get(cleaned.lower(), cleaned)


def normalize_skill_list(skills: list[str]) -> list[str]:
    """Deduplicate and canonicalize a list of skill names."""
    seen: set[str] = set()
    result: list[str] = []
    for skill in skills:
        canon = normalize_skill_name(skill)
        key = canon.lower()
        if key and key not in seen:
            seen.add(key)
            result.append(canon)
    return result
