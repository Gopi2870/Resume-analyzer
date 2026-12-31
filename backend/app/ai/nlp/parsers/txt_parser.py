from pathlib import Path


def extract_text_from_txt(file_path: Path) -> str:
    """Extract text from a plain-text resume file."""
    return file_path.read_text(encoding="utf-8", errors="replace").strip()
