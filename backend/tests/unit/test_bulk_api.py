from app.api.v1.bulk import BulkCandidateItem, BulkEvaluateRequest, evaluate_candidates_bulk
from app.models.user import User


def test_bulk_evaluate_ranks_candidates() -> None:
    req = BulkEvaluateRequest(
        job_description="Looking for Python FastAPI PostgreSQL Docker engineer",
        candidates=[
            BulkCandidateItem(candidate_name="Bob", resume_text="Graphic designer Photoshop Illustrator"),
            BulkCandidateItem(candidate_name="Alice", resume_text="Python FastAPI PostgreSQL Docker engineer"),
        ],
    )
    dummy_user = User(id="u1", email="recruiter@example.com", hashed_password="x", full_name="Recruiter")
    res = evaluate_candidates_bulk(req, dummy_user)
    assert res["total_evaluated"] == 2
    assert res["candidates"][0]["candidate_name"] == "Alice"
