from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.dependencies.auth import require_role
from app.models.user import User

router = APIRouter(prefix="/admin/config", tags=["admin-config"])

_MODEL_CONFIG = {
    "ai_provider": "local",
    "embedding_model": "all-MiniLM-L6-v2",
    "spacy_model": "en_core_web_sm",
    "max_upload_mb": 10,
}


class ModelConfigUpdate(BaseModel):
    ai_provider: str | None = None
    embedding_model: str | None = None
    spacy_model: str | None = None
    max_upload_mb: int | None = None


@router.get("")
def get_model_config(_: User = Depends(require_role("admin"))) -> dict:
    return dict(_MODEL_CONFIG)


@router.put("")
def update_model_config(
    payload: ModelConfigUpdate,
    _: User = Depends(require_role("admin")),
) -> dict:
    for k, v in payload.model_dump(exclude_none=True).items():
        _MODEL_CONFIG[k] = v
    return dict(_MODEL_CONFIG)
