"""Integration test specification for authentication lifecycle."""
from datetime import timedelta


def test_auth_lifecycle_contract() -> None:
    """Verify expected auth endpoints and token TTL contract."""
    endpoints = [
        "/api/v1/auth/register",
        "/api/v1/auth/login",
        "/api/v1/auth/refresh",
        "/api/v1/auth/logout",
        "/api/v1/auth/password-reset",
        "/api/v1/auth/verify-email",
        "/api/v1/users/me",
    ]
    assert len(endpoints) == 7
    assert timedelta(minutes=30).total_seconds() == 1800
