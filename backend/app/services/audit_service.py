from sqlalchemy.orm import Session
from app.models.audit import AuditLog


def record_audit_event(
    db: Session,
    action: str,
    resource: str,
    user_id: str | None = None,
    details: str | None = None,
) -> AuditLog:
    """Persist an immutable audit log entry."""
    entry = AuditLog(user_id=user_id, action=action, resource=resource, details=details)
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry
