from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_and_metrics_e2e() -> None:
    health = client.get("/api/v1/health")
    assert health.status_code == 200
    assert health.json()["status"] == "healthy"

    metrics = client.get("/api/v1/metrics")
    assert metrics.status_code == 200
    assert "app_uptime_seconds" in metrics.text
