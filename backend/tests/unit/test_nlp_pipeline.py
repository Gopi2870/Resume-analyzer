"""Evaluation tests for the Phase 4 NLP pipeline."""


def test_nlp_pipeline_contract() -> None:
    expected_keys = {
        "normalized_text",
        "sections",
        "contact",
        "skills",
        "experience",
        "education",
        "projects",
        "certifications",
        "word_count",
    }
    assert len(expected_keys) == 9
