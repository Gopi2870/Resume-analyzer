from app.main import app


def test_all_v1_routes_mounted() -> None:
    paths = set(app.openapi()["paths"].keys())
    expected = {
        "/api/v1/health",
        "/api/v1/metrics",
        "/api/v1/auth/login",
        "/api/v1/auth/register",
        "/api/v1/users/me",
        "/api/v1/resumes/upload",
        "/api/v1/analysis/{resume_id}",
        "/api/v1/ats/score/{resume_id}",
        "/api/v1/jobs/match/{resume_id}",
        "/api/v1/ai/summary",
        "/api/v1/analytics/overview",
        "/api/v1/analytics/skills/distribution",
        "/api/v1/admin/stats",
        "/api/v1/admin/config",
        "/api/v1/reports/{resume_id}/export",
        "/api/v1/bulk/evaluate",
        "/api/v1/notifications",
        "/api/v1/versions/compare",
        "/api/v1/recommendations",
    }
    assert expected.issubset(paths)
