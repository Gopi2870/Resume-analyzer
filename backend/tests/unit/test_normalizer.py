from app.ai.nlp.normalizer import normalize_resume_text


def test_normalize_resume_text() -> None:
    raw = "  Jane   Doe \r\n\r\n\r\n  Python\t\tDeveloper  "
    cleaned = normalize_resume_text(raw)
    assert cleaned == "Jane Doe\n\nPython Developer"
