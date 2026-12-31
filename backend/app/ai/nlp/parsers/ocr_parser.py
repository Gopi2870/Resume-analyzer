from pathlib import Path


def extract_text_with_ocr(file_path: Path) -> str:
    """Extract text from scanned PDF or image resumes using pytesseract/PIL if available."""
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        return ""

    ext = file_path.suffix.lower()
    if ext in {".png", ".jpg", ".jpeg", ".webp", ".tiff"}:
        with Image.open(file_path) as img:
            return pytesseract.image_to_string(img).strip()
    return ""
