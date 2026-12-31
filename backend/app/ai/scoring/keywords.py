import re

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were",
    "have", "has", "will", "your", "our", "you", "not", "but", "all", "any",
}


def _tokenize(text: str) -> set[str]:
    tokens = re.findall(r"[a-zA-Z0-9+#.]{2,}", text.lower())
    return {t for t in tokens if t not in STOPWORDS}


def score_keyword_relevance(resume_text: str, job_description: str | None) -> dict:
    """Compute keyword overlap between resume text and optional job description."""
    resume_tokens = _tokenize(resume_text)
    if not job_description or not job_description.strip():
        return {
            "score": 75.0 if len(resume_tokens) >= 40 else 50.0,
            "matched": [],
            "missing": [],
        }
    jd_tokens = _tokenize(job_description)
    if not jd_tokens:
        return {"score": 75.0, "matched": [], "missing": []}

    matched = sorted(resume_tokens & jd_tokens)
    missing = sorted(jd_tokens - resume_tokens)
    ratio = len(matched) / len(jd_tokens)
    return {
        "score": round(min(100.0, ratio * 100.0), 2),
        "matched": matched[:30],
        "missing": missing[:30],
    }
