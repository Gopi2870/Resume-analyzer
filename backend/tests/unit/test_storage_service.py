import pytest
from fastapi import HTTPException
from app.services.storage_service import StorageService


def test_storage_saves_valid_txt(tmp_path) -> None:
    svc = StorageService(base_dir=str(tmp_path))
    path = svc.save_bytes("user-1", "resume.txt", b"Python Developer", "text/plain")
    assert path.exists()
    assert path.read_bytes() == b"Python Developer"


def test_storage_rejects_invalid_extension(tmp_path) -> None:
    svc = StorageService(base_dir=str(tmp_path))
    with pytest.raises(HTTPException) as exc:
        svc.save_bytes("user-1", "malware.exe", b"MZ", "application/octet-stream")
    assert exc.value.status_code == 400
