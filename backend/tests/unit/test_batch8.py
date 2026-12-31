from app.ai.nlp.extractors.skills import extract_skills


def test_skill_category_aggregation() -> None:
    skills = extract_skills("Python FastAPI PostgreSQL Docker React")
    categories = {s["category"] for s in skills}
    assert "languages" in categories
    assert "backend" in categories
    assert "databases" in categories
