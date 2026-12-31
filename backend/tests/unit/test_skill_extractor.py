from app.ai.nlp.extractors.skills import extract_skills


def test_extract_skills() -> None:
    text = "Experienced in Python, FastAPI, PostgreSQL, Docker, and React."
    skills = extract_skills(text)
    names = {s["name"] for s in skills}
    assert {"Python", "FastAPI", "PostgreSQL", "Docker", "React"}.issubset(names)
