from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session
from app.ai.nlp.parsers.dispatcher import extract_resume_text
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.resume_repository import ResumeRepository
from app.schemas.resume import ResumeDetailResponse, ResumeResponse
from app.services.storage_service import StorageService

router = APIRouter(prefix="/resumes", tags=["resumes"])


@router.post("/upload", response_model=ResumeDetailResponse, status_code=status.HTTP_201_CREATED)
async def upload_resume(
    file: UploadFile = File(...),
    title: str = Form("My Resume"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ResumeDetailResponse:
    data = await file.read()
    storage = StorageService()
    saved_path = storage.save_bytes(
        user_id=current_user.id,
        filename=file.filename or "resume.txt",
        data=data,
        content_type=file.content_type,
    )
    raw_text = extract_resume_text(saved_path)
    repo = ResumeRepository(db)
    resume = repo.create_resume_with_version(
        user_id=current_user.id,
        title=title,
        raw_text=raw_text,
        original_filename=file.filename or "resume.txt",
        storage_path=str(saved_path),
        mime_type=file.content_type or "application/octet-stream",
        size_bytes=len(data),
    )
    return ResumeDetailResponse.model_validate(resume)


@router.get("", response_model=list[ResumeResponse])
def list_resumes(
    skip: int = 0,
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[ResumeResponse]:
    resumes = ResumeRepository(db).list_by_user(current_user.id, skip=skip, limit=limit)
    return [ResumeResponse.model_validate(r) for r in resumes]


@router.get("/{resume_id}", response_model=ResumeDetailResponse)
def get_resume(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ResumeDetailResponse:
    resume = ResumeRepository(db).get_by_id_for_user(resume_id, current_user.id)
    if resume is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    return ResumeDetailResponse.model_validate(resume)


@router.delete("/{resume_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resume(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> None:
    repo = ResumeRepository(db)
    resume = repo.get_by_id_for_user(resume_id, current_user.id)
    if resume is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    repo.delete_resume(resume)
