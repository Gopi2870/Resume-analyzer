import uuid
from pathlib import Path
from fastapi import HTTPException, status

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
ALLOWED_MIME_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "text/plain",
}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


class StorageService:
    """Secure local file storage with extension, MIME, size, and path-traversal checks."""

    def __init__(self, base_dir: str = "./uploads") -> None:
        self.base_dir = Path(base_dir).resolve()
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def validate_file(self, filename: str, content_type: str | None, size_bytes: int) -> str:
        ext = Path(filename).suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported file extension '{ext}'. Allowed: pdf, docx, txt.",
            )
        if content_type and content_type not in ALLOWED_MIME_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported MIME type '{content_type}'.",
            )
        if size_bytes <= 0 or size_bytes > MAX_FILE_SIZE_BYTES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File size must be between 1 byte and 10 MB.",
            )
        return ext

    def save_bytes(self, user_id: str, filename: str, data: bytes, content_type: str | None) -> Path:
        ext = self.validate_file(filename, content_type, len(data))
        safe_user_dir = (self.base_dir / Path(user_id).name).resolve()
        if not str(safe_user_dir).startswith(str(self.base_dir)):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid user path.")
        safe_user_dir.mkdir(parents=True, exist_ok=True)

        target = (safe_user_dir / f"{uuid.uuid4()}{ext}").resolve()
        target.write_bytes(data)
        return target
