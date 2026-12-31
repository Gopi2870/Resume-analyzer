from app.ai.scoring.density import analyze_keyword_density
from app.models.workspace import RecruiterWorkspace, UserPreference


def test_keyword_density() -> None:
    res = analyze_keyword_density("Python FastAPI Python Docker Python")
    assert res[0]["keyword"] == "python"
    assert res[0]["count"] == 3


def test_workspace_and_preference_models() -> None:
    pref = UserPreference(user_id="u1", theme="dark", email_notifications=False)
    ws = RecruiterWorkspace(owner_id="u1", name="Engineering Hiring")
    assert pref.theme == "dark"
    assert ws.name == "Engineering Hiring"
