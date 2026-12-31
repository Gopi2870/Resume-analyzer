from pathlib import Path
from app.ai.nlp.parsers.docx_parser import extract_text_from_docx
from app.ai.nlp.parsers.pdf_parser import extract_text_from_pdf
from app.ai.nlp.parsers.txt_parser import extract_text_from_txt


def extract_resume_text(file_path: Path) -> str:
    """Dispatch text extraction based on file extension."""
    ext = file_path.suffix.lower()
    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    if ext == ".docx":
        return extract_text_from_docx(file_path)
    if ext == ".txt":
        return extract_text_from_txt(file_path)
    raise ValueError(f"Unsupported resume file extension: {ext}")
