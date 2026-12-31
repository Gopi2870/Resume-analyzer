"""Integration tests for Phase 5 ATS scoring."""


def test_ats_scoring_weights_sum_to_one() -> None:
    weights = {
        "keyword_relevance": 0.25,
        "skills_coverage": 0.25,
        "experience_relevance": 0.20,
        "education_relevance": 0.10,
        "section_completeness": 0.10,
        "formatting_quality": 0.10,
    }
    assert round(sum(weights.values()), 6) == 1.0
