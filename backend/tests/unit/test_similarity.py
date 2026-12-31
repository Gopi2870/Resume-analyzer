from app.ai.matching.similarity import cosine_similarity_score


def test_cosine_similarity_score() -> None:
    high = cosine_similarity_score(
        "Python FastAPI PostgreSQL backend engineer",
        "Seeking Python FastAPI PostgreSQL engineer",
    )
    low = cosine_similarity_score(
        "Python FastAPI PostgreSQL backend engineer",
        "Graphic designer Photoshop Illustrator",
    )
    assert high > low
    assert 0.0 <= high <= 100.0
