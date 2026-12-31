from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.middleware.rate_limit import RateLimitMiddleware


def test_rate_limit_allows_within_budget() -> None:
    app = FastAPI()
    app.add_middleware(RateLimitMiddleware, max_requests=5, window_seconds=60)

    @app.get("/ok")
    def ok() -> dict[str, str]:
        return {"status": "ok"}

    client = TestClient(app)
    for _ in range(5):
        assert client.get("/ok").status_code == 200
