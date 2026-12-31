import re
from collections import Counter


def analyze_keyword_density(text: str, top_n: int = 15) -> list[dict[str, float | int | str]]:
    """Calculate frequency and percentage density of meaningful terms in resume text."""
    tokens = re.findall(r"[a-zA-Z0-9+#.]{3,}", text.lower())
    total = len(tokens)
    if total == 0:
        return []
    counts = Counter(tokens)
    return [
        {
            "keyword": word,
            "count": count,
            "density_pct": round((count / total) * 100.0, 2),
        }
        for word, count in counts.most_common(top_n)
    ]
