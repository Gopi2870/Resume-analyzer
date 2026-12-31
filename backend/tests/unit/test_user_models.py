from app.models.user import Permission, Role, User, UserProfile, UserRole


def test_user_model_defaults() -> None:
    user = User(email="alice@example.com", hashed_password="hashed", full_name="Alice")
    assert user.email == "alice@example.com"
    assert user.full_name == "Alice"
    assert Role(name="admin").name == "admin"
    assert Permission(code="resume:read").code == "resume:read"
    assert UserProfile(user_id="123", target_role="Backend Developer").target_role == "Backend Developer"
    assert UserRole(user_id="123", role_id="456").role_id == "456"
