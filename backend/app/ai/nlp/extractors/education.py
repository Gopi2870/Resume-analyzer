import re

DEGREE_RE = re.compile(
    r"\b(B\.?S\.?|B\.?A\.?|B\.?Tech|M\.?S\.?|M\.?A\.?|M\.?Tech|Ph\.?D\.?|Bachelor|Master|MBA|Associate)\b",
    re.IGNORECASE,
)
YEAR_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")


def extract_education(education_text: str) -> list[dict[str, str]]:
    """Extract degree and graduation year entries from the education section."""
    if not education_text:
        return []
    entries: list[dict[str, str]] = []
    for line in education_text.split("\n"):
        line = line.strip()
        if not line:
            continue
        deg = DEGREE_RE.search(line)
        yr = YEAR_RE.search(line)
        if deg or yr:
            entries.append(
                {
                    "degree": deg.group(0) if deg else "",
                    "year": yr.group(0) if yr else "",
                    "raw": line,
                }
            )
    return entries
