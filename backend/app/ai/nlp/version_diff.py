import difflib
import hashlib


def compute_content_hash(text: str) -> str:
    """Compute a normalized SHA-256 fingerprint for duplicate resume detection."""
    normalized = " ".join(text.lower().split())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def diff_resume_versions(old_text: str, new_text: str) -> dict:
    """Compare two resume versions and return added, removed, and similarity ratio."""
    old_lines = [line.strip() for line in old_text.splitlines() if line.strip()]
    new_lines = [line.strip() for line in new_text.splitlines() if line.strip()]
    matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
    added = []
    removed = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ("replace", "insert"):
            added.extend(new_lines[j1:j2])
        if tag in ("replace", "delete"):
            removed.extend(old_lines[i1:i2])
    return {
        "similarity_ratio": round(matcher.ratio() * 100, 2),
        "added_lines": added,
        "removed_lines": removed,
        "is_duplicate": compute_content_hash(old_text) == compute_content_hash(new_text),
    }
