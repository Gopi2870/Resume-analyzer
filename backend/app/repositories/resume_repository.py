from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.resume import Resume, ResumeFile, ResumeVersion


class ResumeRepository:
    """Data access layer for resumes, versions, and uploaded file metadata."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def list_by_user(self, user_id: str, skip: int = 0, limit: int = 20) -> list[Resume]:
        stmt = (
            select(Resume)
            .where(Resume.user_id == user_id)
            .order_by(Resume.updated_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(stmt))

    def get_by_id_for_user(self, resume_id: str, user_id: str) -> Resume | None:
        return self.db.scalar(
            select(Resume).where(Resume.id == resume_id, Resume.user_id == user_id)
        )

    def create_resume_with_version(
        self,
        user_id: str,
        title: str,
        raw_text: str,
        original_filename: str,
        storage_path: str,
        mime_type: str,
        size_bytes: int,
    ) -> Resume:
        resume = Resume(user_id=user_id, title=title, current_version=1)
        self.db.add(resume)
        self.db.flush()

        version = ResumeVersion(resume_id=resume.id, version_number=1, raw_text=raw_text)
        self.db.add(version)
        self.db.flush()

        file_rec = ResumeFile(
            version_id=version.id,
            original_filename=original_filename,
            storage_path=storage_path,
            mime_type=mime_type,
            size_bytes=size_bytes,
        )
        self.db.add(file_rec)
        self.db.commit()
        self.db.refresh(resume)
        return resume

    def delete_resume(self, resume: Resume) -> None:
        self.db.delete(resume)
        self.db.commit()
