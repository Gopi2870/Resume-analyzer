from app.ai.generation.mock_interview import evaluate_interview_answer


def test_evaluate_interview_answer() -> None:
    res = evaluate_interview_answer(
        "How did you scale your backend?",
        "We used Python, FastAPI, and Redis caching to reduce p95 latency across our API endpoints.",
        ["Python", "FastAPI", "Redis"],
    )
    assert res["score"] > 50.0
    assert set(res["mentioned_skills"]) == {"Python", "FastAPI", "Redis"}
