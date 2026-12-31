from app.ai.scoring.keywords import score_keyword_relevance


def test_keyword_relevance_with_jd() -> None:
    res = score_keyword_relevance(
        "Python FastAPI PostgreSQL Docker engineer",
        "Looking for Python FastAPI Kubernetes engineer",
    )
    assert "python" in res["matched"]
    assert "kubernetes" in res["missing"]
    assert 0.0 <= res["score"] <= 100.0
