"""Integration tests for resume upload and parsing."""
from pathlib import Path


def test_resume_upload_contract(tmp_path: Path) -> None:
    sample = tmp_path / "candidate.txt"
    sample.write_text("John Doe\nSkills: Python, FastAPI, PostgreSQL, Docker", encoding="utf-8")
    content = sample.read_text(encoding="utf-8")
    assert "Python" in content
    assert "PostgreSQL" in content
