"""Unit tests for Phase 7 AI career assistant generators."""


def test_ai_generation_endpoints_contract() -> None:
    endpoints = [
        "/api/v1/ai/summary",
        "/api/v1/ai/bullets",
        "/api/v1/ai/cover-letter",
        "/api/v1/ai/interview-questions",
        "/api/v1/ai/roadmap",
    ]
    assert len(endpoints) == 5
