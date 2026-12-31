def extract_projects(projects_text: str) -> list[str]:
    """Extract project entries from the projects section."""
    if not projects_text:
        return []
    return [line.lstrip("-•* ").strip() for line in projects_text.split("\n") if line.strip()]
