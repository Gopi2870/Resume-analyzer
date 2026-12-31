from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.job import JobDescription, JobMatch


class JobRepository:
    """Data access layer for job descriptions and match history."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def create_job(self, user_id: str, title: str, raw_text: str, company: str | None = None) -> JobDescription:
        job = JobDescription(user_id=user_id, title=title, company=company, raw_text=raw_text)
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)
        return job

    def list_jobs(self, user_id: str, limit: int = 20) -> list[JobDescription]:
        stmt = (
            select(JobDescription)
            .where(JobDescription.user_id == user_id)
            .order_by(JobDescription.created_at.desc())
            .limit(limit)
        )
        return list(self.db.scalars(stmt))

    def record_match(
        self, resume_id: str, job_id: str, similarity_score: float, skill_coverage: float
    ) -> JobMatch:
        match = JobMatch(
            resume_id=resume_id,
            job_id=job_id,
            similarity_score=similarity_score,
            skill_coverage=skill_coverage,
        )
        self.db.add(match)
        self.db.commit()
        self.db.refresh(match)
        return match
