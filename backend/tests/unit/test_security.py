from datetime import timedelta
from app.core.security import (
    create_jwt_token,
    decode_jwt_token,
    hash_password,
    verify_password,
)


def test_password_hashing_and_verification() -> None:
    hashed = hash_password("StrongPass123!")
    assert hashed != "StrongPass123!"
    assert verify_password("StrongPass123!", hashed) is True
    assert verify_password("WrongPass", hashed) is False


def test_jwt_create_and_decode() -> None:
    secret = "test-secret-key"
    token = create_jwt_token("user-123", secret, timedelta(minutes=15), token_type="access")
    payload = decode_jwt_token(token, secret)
    assert payload is not None
    assert payload["sub"] == "user-123"
    assert payload["type"] == "access"
    assert decode_jwt_token(token, "wrong-secret") is None
