def extract_certifications(cert_text: str) -> list[str]:
    """Extract certification titles from the certifications section."""
    if not cert_text:
        return []
    return [line.lstrip("-•* ").strip() for line in cert_text.split("\n") if line.strip()]
