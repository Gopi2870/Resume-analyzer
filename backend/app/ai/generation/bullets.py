from app.ai.generation.provider import get_ai_provider


def improve_bullet_point(bullet: str) -> str:
    """Improve clarity and action-verb framing without fabricating metrics or facts."""
    cleaned = bullet.strip().lstrip("-•* ")
    if not cleaned:
        return ""
    fallback = f"Spearheaded {cleaned[0].lower()}{cleaned[1:]}" if not cleaned.lower().startswith(
        ("built", "designed", "developed", "led", "implemented", "architected", "spearheaded")
    ) else cleaned
    return get_ai_provider().generate(f"Improve bullet truthfully: {cleaned}", fallback)
