from app.api.v1.system_config import ModelConfigUpdate, get_model_config, update_model_config
from app.models.user import User


def test_admin_model_config() -> None:
    admin = User(id="a1", email="admin@example.com", hashed_password="x", full_name="Admin")
    cfg = get_model_config(admin)
    assert cfg["ai_provider"] == "local"
    updated = update_model_config(ModelConfigUpdate(max_upload_mb=15), admin)
    assert updated["max_upload_mb"] == 15
