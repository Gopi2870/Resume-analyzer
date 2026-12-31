from pathlib import Path
import pytest
from app.ai.nlp.parsers.txt_parser import extract_text_from_txt


def test_txt_parser(tmp_path: Path) -> None:
    sample = tmp_path / "resume.txt"
    sample.write_text("Jane Doe\nPython, FastAPI, PostgreSQL", encoding="utf-8")
    text = extract_text_from_txt(sample)
    assert "Jane Doe" in text
    assert "FastAPI" in text
