import re

DATE_RANGE_RE = re.compile(
    r"((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}|\d{4})\s*[-–—to]+\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}|\d{4}|Present|Current)",
    re.IGNORECASE,
)


def extract_experience(experience_text: str) -> list[dict[str, str]]:
    """Extract structured experience entries from the experience section."""
    if not experience_text:
        return []
    entries: list[dict[str, str]] = []
    for line in experience_text.split("\n"):
        line = line.strip()
        if not line:
            continue
        match = DATE_RANGE_RE.search(line)
        if match:
            entries.append(
                {
                    "title_line": DATE_RANGE_RE.sub("", line).strip(" -–—|,"),
                    "start_date": match.group(1),
                    "end_date": match.group(2),
                }
            )
    return entries
