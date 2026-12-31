from app.ai.scoring.engine import compute_ats_score


def compare_ats_before_after(
    before_text: str,
    after_text: str,
    job_description: str | None = None,
) -> dict:
    """Compare ATS compatibility scores before and after resume edits."""
    before = compute_ats_score(before_text, job_description)
    after = compute_ats_score(after_text, job_description)
    delta = round(after["overall_score"] - before["overall_score"], 2)
    dim_deltas = {
        k: round(after["dimensions"][k] - before["dimensions"][k], 2)
        for k in before["dimensions"]
    }
    return {
        "before_score": before["overall_score"],
        "after_score": after["overall_score"],
        "overall_delta": delta,
        "dimension_deltas": dim_deltas,
    }
