import pytest
from pydantic import ValidationError
from app.schemas.auth import RegisterRequest, TokenResponse
from app.schemas.user import UserProfileUpdate


def test_register_request_validation() -> None:
    req = RegisterRequest(email="alice@example.com", password="Password123!", full_name="Alice")
    assert req.email == "alice@example.com"

    with pytest.raises(ValidationError):
        RegisterRequest(email="alice@example.com", password="short", full_name="Alice")


def test_token_and_profile_schemas() -> None:
    tok = TokenResponse(access_token="abc", refresh_token="def")
    assert tok.token_type == "bearer"
    prof = UserProfileUpdate(target_role="AI/ML Engineer", experience_years=3)
    assert prof.experience_years == 3
