from app.services.pdf_export import generate_resume_pdf_bytes


def test_generate_resume_pdf_bytes() -> None:
    data = generate_resume_pdf_bytes("Jane Doe", "Python Developer")
    assert isinstance(data, bytes)
    assert len(data) > 0
