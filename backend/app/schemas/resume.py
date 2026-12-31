from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ResumeSectionResponse(BaseModel):
    id: str
    section_name: str
    content: str
    model_config = ConfigDict(from_attributes=True)


class ResumeVersionResponse(BaseModel):
    id: str
    version_number: int
    raw_text: str
    created_at: datetime
    sections: list[ResumeSectionResponse] = []
    model_config = ConfigDict(from_attributes=True)


class ResumeResponse(BaseModel):
    id: str
    user_id: str
    title: str
    current_version: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ResumeDetailResponse(ResumeResponse):
    versions: list[ResumeVersionResponse] = []
