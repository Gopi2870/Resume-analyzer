def analyze_skill_gap(resume_skills: list[str], required_skills: list[str]) -> dict:
    """Compare candidate skills against job-required skills."""
    res_set = {s.lower(): s for s in resume_skills}
    req_set = {s.lower(): s for s in required_skills}

    if not req_set:
        return {"coverage": 100.0, "matched": [], "missing": []}

    matched = [req_set[k] for k in sorted(req_set.keys() & res_set.keys())]
    missing = [req_set[k] for k in sorted(req_set.keys() - res_set.keys())]
    coverage = round((len(matched) / len(req_set)) * 100.0, 2)
    return {
        "coverage": coverage,
        "matched": matched,
        "missing": missing,
    }
