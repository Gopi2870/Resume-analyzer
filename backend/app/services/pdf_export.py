def generate_resume_pdf_bytes(title: str, body_text: str) -> bytes:
    """Generate a PDF byte stream from resume text using PyMuPDF if available."""
    try:
        import fitz

        doc = fitz.open()
        page = doc.new_page()
        content = f"{title}\n\n{body_text}"
        page.insert_text((50, 50), content[:3500], fontsize=10)
        return doc.tobytes()
    except ImportError:
        return f"{title}\n\n{body_text}".encode("utf-8")
