from app.ai.nlp.section_detector import detect_sections


def test_detect_sections() -> None:
    text = (
        "Jane Doe\njane@example.com\n\n"
        "Technical Skills\nPython, FastAPI, PostgreSQL\n\n"
        "Work Experience\nBackend Engineer at Acme (2022-2025)\n\n"
        "Education\nB.S. Computer Science"
    )
    sections = detect_sections(text)
    assert "Python" in sections["skills"]
    assert "Acme" in sections["experience"]
    assert "Computer Science" in sections["education"]
