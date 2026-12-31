from app.api.v1.versions import VersionCompareRequest, compare_versions
from app.models.subscription import Subscription
from app.models.user import User


def test_version_compare_endpoint() -> None:
    req = VersionCompareRequest(
        old_text="Developer\nPython",
        new_text="Summary\nExperienced\nSkills\nPython, FastAPI, Docker\nEducation\nB.S. CS",
    )
    user = User(id="u1", email="a@b.com", hashed_password="x", full_name="Alice")
    res = compare_versions(req, user)
    assert res["diff"]["is_duplicate"] is False
    assert res["ats_comparison"]["overall_delta"] > 0


def test_subscription_model() -> None:
    sub = Subscription(user_id="u1", plan_name="pro", status="active")
    assert sub.plan_name == "pro"
